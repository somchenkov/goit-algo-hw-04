def total_salary(file):
    all_salaries = []

    #check if the file exists
    try:
        fh = open(file, 'r')
    except FileNotFoundError:
        print("file not found.")
        return 0,0


    with fh:
        for line in fh:
            all_salaries.append(int(line.split(",")[1])) #save all salaries into all_salaries
    #calculate summary and average salary, and return it
    return sum(all_salaries), round(sum(all_salaries) / len(all_salaries), 2) if all_salaries else 0



total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")