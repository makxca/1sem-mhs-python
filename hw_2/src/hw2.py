from latexthings import latexImage, wrapLatex, latexTable

if __name__ == "__main__":
    print(
        wrapLatex(
            latexTable(
                [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9'], ['10', '11', '12']]
            ) + latexImage('./png.png')
        )
    )
