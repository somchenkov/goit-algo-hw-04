

def get_cats_info(path):
    cats_info = []
    #check if file exists and open
    try:
        fh = open(path, 'r', encoding='utf-8')
    except FileNotFoundError:
        return print("file not found.")

    with fh:
        for line in fh:
            try:
                parts = line.strip().split(',') # remove any spaces, split data with delimiter ','
                cat = {
                    "id": parts[0],
                    "name": parts[1],
                    "age": int(parts[2])
                }
                cats_info.append(cat) #save information about each cat into ats_info
            except ValueError:
                continue
    return cats_info

cats_info = get_cats_info("cats_file.txt")
print(cats_info)