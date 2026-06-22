@echo off
echo Starting TinyLlama server on GTX 1050...
echo.
echo Config: ctx 4096, Flash Attention ON, -fit off
echo Port: 8080
echo.

C:\Users\vinie\llama-cpp\llama-server.exe ^
    -m C:\Users\vinie\llama-cpp\tinyllama-q4_0.gguf ^
    -fa on ^
    -b 512 ^
    -t 4 ^
    --ctx-size 4096 ^
    --port 8080 ^
    --parallel 1 ^
    -fit off ^
    --no-warmup

pause
