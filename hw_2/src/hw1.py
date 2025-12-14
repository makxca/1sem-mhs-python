from latexthings import latexTable

if __name__ == "__main__":
    print(latexTable([['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9'], ['10', '11', '12']]), end='\n\n')
    print(latexTable([['1', '2', '3', 'x'], ['4', '5', '6'], ['7', '8', '9'], ['10', '11', '12']]))
