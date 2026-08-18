def highest(file, max_m=600): 
        mark = len(str(max_m))+1
        file2 = open("students_11.txt", "w")
        with open(f'{file}.txt','r') as file:
            data=file.read()
            file.close()

        roll=data.split()
        i=0
        count=0
        main=[]
        while i<len(roll):
            ch=roll[i]
            if ch.isdigit() and len(ch)==6:
                if i == (len(roll)-1):
                    pass
                else:
                    try:
                        k=1
                        gh=roll[i+k]
                        mh=[]
                        while not(gh.isdigit()):
                            mh.append(gh)
                            k=k+1
                            gh=roll[i+k]
                        if gh.isdigit() and len(gh)<mark and int(gh)<max_m:
                            data_set=(ch,gh, mh)
                            main.append(data_set)
                            file2.write(str(data_set)+"\n")
                            #print(data_set)
                        else:
                            i=i+1
                            continue
                    except:
                        break
            i=i+1
        file2.close()
        print(len(main))
        return main
def high(main,  filen="11th result sorted.txt"):
    rang = len(main)
    count = 0
    topper = []
    while count < rang:
        print(count)
        try:
            high = main[0]
            for i in range(1, len(main)):
                if int(main[i][1]) > int(high[1]):
                    high = main[i]
    
            topper.append(high)
            main.remove(high)
    
            inc = 1
            for k in range(len(topper)):
                if topper[k][1] == high[1] and topper[k] != high:
                    inc = 0
                    break
    
            if inc == 1:
                count += 1
        except:
            break
    k=1
    file=open(filen,'w')

    while k<=rang:
        for j in topper:
                try:
                    index=topper.index(j)
                    if topper[index-1][1]==j[1]:
                        k=k
                    else:
                        k=k+1
                    name=j[2]
                    try: 
                        try:
                            name=name[0]+" "+name[1] + " "+ name[2]
                            print(name)
                        except:
                            name=name[0]+" "+name[1]
                            print(name)
                    except:
                        name=name[0]
                        print(name)
                    print(f'{str(int(k)-1)}. {j[0]}:{j[1]}', end='\n')
                    file.write(f'{str(int(k)-1)}. {name} {j[0]}:{j[1]}, {str((int(j[1])/555)*100)[0:4]}\n')
                except:
                    break
    print(f"Total students: {len(topper)}")
    
    return topper

file = input ("Enter gazzet file path (txt): ")
max_m = input("Enter the maximum marks in the file: ")
output_file = input("Enter output file path: ")

main = highest(file, max_m=max_m)
high(main, filen=output_file)

#import file
