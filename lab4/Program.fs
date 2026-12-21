open System

let tupleFunc (a, b) = (a + b, a * b)
let curriedFunc a b = (a + b, a * b)

let rec sumRange a b =
    if a > b then 0
    else a + sumRange (a + 1) b

let sumRangeTail a b =
    let rec loop cur acc =
        if cur > b then acc
        else loop (cur + 1) (acc + cur)
    loop a 0

let rec stateRed n =
    if n <= 0 then
        printfn "Стоп"
    else
        printfn "Красный"
        stateGreen (n - 1)
and stateGreen n =
    if n <= 0 then
        printfn "Стоп"
    else
        printfn "Зеленый"
        stateYellow (n - 1)
and stateYellow n =
    if n <= 0 then
        printfn "Стоп"
    else
        printfn "Желтый"
        stateRed (n - 1)

let sumLambdaTuple (a: int, b: int, c: int, f: int -> int -> int -> int) = f a b c
let sumLambdaCurried (a: int) (b: int) (c: int) (f: int -> int -> int -> int) = f a b c

let makeGenericTuple a b c = (a, b, c)
let makeTypedTuple a b c = (a + 0, b + 0.0, c + "")

let addThree op a b c = op (op a b) c
let addThreeInt = addThree (fun (x: int) y -> x + y)
let addThreeFloat = addThree (fun (x: float) y -> x + y)
let addThreeString = addThree (fun (x: string) y -> x + y)

let evenPowers = [ for x in [1..10] do if x % 2 = 0 then yield (x, x * x, x * x * x) ]

let rec squaresIf (lst: int list) =
    if lst.IsEmpty then []
    else (lst.Head * lst.Head) :: squaresIf lst.Tail

let rec squaresMatch = function
    | [] -> []
    | lst -> (lst.Head * lst.Head) :: squaresMatch lst.Tail

let numbers = [5; 2; 8; 1; 4]
let extra = [10; 20; 30]

let res1Pipe =
    numbers
    |> List.filter (fun x -> x > 2)
    |> List.sort
    |> List.map (fun x -> x * 2)
    |> List.sum

let res2Pipe =
    numbers
    |> List.filter (fun x -> x > 2)
    |> List.sort
    |> List.map (fun x -> x * 2)
    |> List.fold (fun acc x -> acc + x) 0

let res3Pipe =
    numbers
    |> List.filter (fun x -> x > 2)
    |> List.sort
    |> List.map (fun x -> x * 2)
    |> List.zip extra

let combo1 =
    List.filter (fun x -> x > 2)
    >> List.sort
    >> List.map (fun x -> x * 2)
    >> List.sum

let combo2 =
    List.filter (fun x -> x > 2)
    >> List.sort
    >> List.map (fun x -> x * 2)
    >> List.fold (fun acc x -> acc + x) 0

let combo3 =
    List.filter (fun x -> x > 2)
    >> List.sort
    >> List.map (fun x -> x * 2)
    >> List.zip extra

let res1Comp = combo1 numbers
let res2Comp = combo2 numbers
let res3Comp = combo3 numbers

[<EntryPoint>]
let main argv =
    printfn "1. Кортеж и каррирование: %A | %A" (tupleFunc (3, 4)) (curriedFunc 3 4)
    printfn "2. Обычная рекурсия (1..5): %d" (sumRange 1 5)
    printfn "3. Хвостовая рекурсия (1..5): %d" (sumRangeTail 1 5)
    printfn "4. Конечный автомат:"
    stateRed 4
    printfn "5. Лямбда (кортеж и каррирование): %d | %d"
        (sumLambdaTuple (1, 2, 3, fun x y z -> x + y + z))
        (sumLambdaCurried 1 2 3 (fun x y z -> x + y + z))
    printfn "6. Обобщенный и типизированный кортежи: %A | %A"
        (makeGenericTuple "текст" 10 true)
        (makeTypedTuple 5 2.5 "привет")
    printfn "7. Двухэтапное сложение: %d | %.1f | %s"
        (addThreeInt 1 2 3)
        (addThreeFloat 1.5 2.5 3.0)
        (addThreeString "F" "#" "!")
    printfn "8. List comprehension: %A" evenPowers
    printfn "9. Квадраты (if и match): %A | %A" (squaresIf [1; 2; 3; 4]) (squaresMatch [1; 2; 3; 4])
    printfn "10 (|>): %d | %d | %A" res1Pipe res2Pipe res3Pipe
    printfn "10 (>>): %d | %d | %A" res1Comp res2Comp res3Comp
    0