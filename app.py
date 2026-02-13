with open( "data_input.txt", "r",encoding="utf-8", ) as f_inp,\
    open("data_output.txt", "w", encoding="utf-8") as f_out:
        line = f_inp.readline().strip()
        i = 0 
        while line != "" :
            i = i + 1
            data = str(i) + ". " + line + "\n"
            print(data.strip())
            f_out.write(data)
            line = f_inp.readline().strip()

