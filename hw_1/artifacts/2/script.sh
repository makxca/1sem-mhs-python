set -x
set +e
python ./tail.py nonexistentfile
python ./nl.py nl.py | python ./tail.py
python ./nl.py nl.py > file1.txt; python ./nl.py tail.py > file2.txt; python ./tail.py file1.txt file2.txt
