class InvalidScoreError(Exception):
    pass
try:
    file=open("grades.txt",'r')
    for f in file:
        parts=[x.strip() for x in f.split(",")]
        if len(parts)!=4:
            raise InvalidScoreError("Invalid number of scores")
        try:
            marks=[int(x) for x in parts[1:]]
            for m in marks:
                if m<0 or m>100:
                    raise InvalidScoreError("Invalid score")
        except ValueError:
            print("Invalid score")
        except InvalidScoreError as e:
                print(e)
    file.close()
except FileNotFoundError:
    print("FILE NOT FOUND")
finally:
    print("FILE OPENED SUCESSFULLY")




