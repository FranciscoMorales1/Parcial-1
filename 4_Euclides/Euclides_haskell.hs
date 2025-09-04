mcd :: Int -> Int -> Int
mcd a 0 = a
mcd a b = mcd b (a `mod` b)

main :: IO ()
main = do
    putStrLn "Ingrese el primer numero:"
    entrada1 <- getLine
    putStrLn "Ingrese el segundo numero:"
    entrada2 <- getLine
    let x = read entrada1 :: Int
    let y = read entrada2 :: Int
    putStrLn ("El MCD de " ++ show x ++ " y " ++ show y ++ " es " ++ show (mcd x y))
