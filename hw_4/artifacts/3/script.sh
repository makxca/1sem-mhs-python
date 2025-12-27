{
    echo "Hello World"
    echo "Test Message 1"
    echo "Test Message 2"
    sleep 16  # 3 msgs * 5 seconds
} | uv run python ./src/processes.py > ./artifacts/3/result.txt
