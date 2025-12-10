set -x
set +e
echo "Test from stdin" | python wc.py
python wc.py artifacts/3/testfile1.txt
python wc.py artifacts/3/testfile1.txt artifacts/3/testfile2.txt
python wc.py nonexistent.txt
