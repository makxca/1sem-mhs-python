set -x
set +e
echo "Hello\nWorld\n\nTest" | python nl.py
echo "Hello\nWorld\n\nTest" > testfile.txt; python nl.py testfile.txt
python nl.py nonexisting.file
