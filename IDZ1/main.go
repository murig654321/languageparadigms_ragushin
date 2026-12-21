package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"sync"
	"time"
)

// ReportRecord описывает ожидаемую структуру одного JSON-файла.
type ReportRecord struct {
	ID     string  `json:"id"`
	Status string  `json:"status"`
	Score  float64 `json:"score"`
}

// FileResult хранит итог проверки конкретного файла.
type FileResult struct {
	FileName string
	Record   ReportRecord
	Err      error
}

// Summary хранит сводную статистику по всей пачке файлов.
type Summary struct {
	TotalFiles int
	ValidFiles int
	Failed     int
	AvgScore   float64
}

// parseAndValidate читает один файл с учётом контекста и проверяет поля.
func parseAndValidate(ctx context.Context, path string) (ReportRecord, error) {
	if err := ctx.Err(); err != nil {
		return ReportRecord{}, err
	}

	f, err := os.Open(path)
	if err != nil {
		return ReportRecord{}, fmt.Errorf("ошибка открытия: %w", err)
	}
	defer f.Close()

	var rec ReportRecord
	if err := json.NewDecoder(f).Decode(&rec); err != nil {
		return ReportRecord{}, fmt.Errorf("ошибка JSON: %w", err)
	}

	if rec.ID == "" {
		return ReportRecord{}, errors.New("пустое поле id")
	}
	if rec.Status != "ok" && rec.Status != "warn" {
		return ReportRecord{}, fmt.Errorf("некорректный status: %s", rec.Status)
	}
	if rec.Score < 0 || rec.Score > 100 {
		return ReportRecord{}, fmt.Errorf("score вне диапазона [0..100]: %.2f", rec.Score)
	}

	return rec, nil
}

// worker забирает пути файлов из канала jobs и отправляет результаты в канал results.
func worker(ctx context.Context, wg *sync.WaitGroup, jobs <-chan string, results chan<- FileResult) {
	defer wg.Done()

	for {
		select {
		case <-ctx.Done():
			return
		case path, ok := <-jobs:
			if !ok {
				return
			}
			rec, err := parseAndValidate(ctx, path)
			results <- FileResult{
				FileName: filepath.Base(path),
				Record:   rec,
				Err:      err,
			}
		}
	}
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Использование: go run . <путь_к_папке_с_json>")
		os.Exit(1)
	}

	dir := os.Args[1]
	entries, err := os.ReadDir(dir)
	if err != nil {
		fmt.Printf("Не удалось прочитать директорию %s: %v\n", dir, err)
		os.Exit(1)
	}

	var files []string
	for _, entry := range entries {
		if !entry.IsDir() && filepath.Ext(entry.Name()) == ".json" {
			files = append(files, filepath.Join(dir, entry.Name()))
		}
	}

	if len(files) == 0 {
		fmt.Println("JSON-файлы не найдены.")
		return
	}

	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()

	const workerCount = 3
	jobs := make(chan string, len(files))
	results := make(chan FileResult, len(files))

	var wg sync.WaitGroup
	for i := 0; i < workerCount; i++ {
		wg.Add(1)
		go worker(ctx, &wg, jobs, results)
	}

	for _, file := range files {
		jobs <- file
	}
	close(jobs)

	go func() {
		wg.Wait()
		close(results)
	}()

	var summary Summary
	var scoreSum float64

	for res := range results {
		summary.TotalFiles++
		if res.Err != nil {
			summary.Failed++
			fmt.Printf("[FAIL] %s: %v\n", res.FileName, res.Err)
			continue
		}
		summary.ValidFiles++
		scoreSum += res.Record.Score
		fmt.Printf("[OK]   %s (id=%s, status=%s, score=%.1f)\n",
			res.FileName, res.Record.ID, res.Record.Status, res.Record.Score)
	}

	if summary.ValidFiles > 0 {
		summary.AvgScore = scoreSum / float64(summary.ValidFiles)
	}

	fmt.Printf("\nИтог: всего=%d, валидных=%d, ошибок=%d, средний score=%.2f\n",
		summary.TotalFiles, summary.ValidFiles, summary.Failed, summary.AvgScore)
}
