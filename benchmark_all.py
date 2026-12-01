import pandas as pd
from openpyxl.formatting.rule import ColorScaleRule
import subprocess
from pathlib import Path
from time import perf_counter
# Create the table: each key is a column name, each list is that column's values
data = {
    "Problem ID": [],
    "Program Type": [],
    "Answer": [],
    "Time (millis)": [],
}




problem_folder_path = Path("Problems/")

for problem_folder in problem_folder_path.iterdir():
    problem_index=int(problem_folder.name)
    print("===== Problem:",problem_index,"======")
    subpath=Path("Problems/"+str(problem_index)+"/")
    filenames=[]
    extensions=[]
    for problem_file in subpath.iterdir():
        filenames+=[problem_file.name]
        extensions+=[problem_file.name.split(".")[1]]

    if ("exe" in extensions):
        print("Running compiled C!")
        command_to_run=[str(subpath / "main.exe")]
        starting_time = perf_counter()
        result = subprocess.run(command_to_run, capture_output=True, text=True)
        elapsed_millis = (perf_counter() - starting_time) * 1000
        output = result.stdout.strip()
        value=output.split(" ")[1]

        data["Problem ID"].append(problem_index)
        data["Program Type"].append("C")
        data["Answer"].append(value)
        data["Time (millis)"].append(elapsed_millis)
        print("C:",output)
    if ("py" in extensions):
        print("Running python!")
        command_to_run=["python", str(subpath / "main.py")]
        starting_time = perf_counter()
        result = subprocess.run(command_to_run, capture_output=True, text=True)
        elapsed_millis = (perf_counter() - starting_time) * 1000
        output = result.stdout.strip()
        value=output.split(" ")[1]

        data["Problem ID"].append(problem_index)
        data["Program Type"].append("Python")
        data["Answer"].append(value)
        data["Time (millis)"].append(elapsed_millis)
        print("Python:",output)
        if ("lua" in extensions):
            print("Running lua!")
            command_to_run=["lua", str(subpath / "main.lua")]
            starting_time = perf_counter()
            result = subprocess.run(command_to_run, capture_output=True, text=True)
            elapsed_millis = (perf_counter() - starting_time) * 1000
            output = result.stdout.strip()
            value=output.split(" ")[1]
    
            data["Problem ID"].append(problem_index)
            data["Program Type"].append("Lua")
            data["Answer"].append(value)
            data["Time (millis)"].append(elapsed_millis)
            print("Lua:",output)
        if ("f90" in extensions):
            print("Running fortran90!")
            command_to_run = [
                "wsl",
                "--",
                "bash",
                "-lc",
                "cd /mnt/c/Users/chris/Documents/project/Project_Euler/Problems/"+str(problem_index)+" && x86_64-w64-mingw32-gfortran -static main.f90  -o fortran_benchmark.exe",
            ]
            subprocess.run(command_to_run, capture_output=False, text=True)
            command_to_run=[str(subpath / "fortran_benchmark")]
            starting_time = perf_counter()
            result=subprocess.run(command_to_run, capture_output=True, text=True)
            elapsed_millis = (perf_counter() - starting_time) * 1000
            output = result.stdout.strip()
            value=output.split(" ")[1]

            command_to_run = ["cmd", "/c", "del", "/f", "/q", str(subpath / "fortran_benchmark.exe")]
            subprocess.run(command_to_run, capture_output=False, text=True)
    
            data["Problem ID"].append(problem_index)
            data["Program Type"].append("Fortran")
            data["Answer"].append(value)
            data["Time (millis)"].append(elapsed_millis)
            print("Fortran:",output)
        
    print()



# Export to Excel
df = pd.DataFrame(data)
with pd.ExcelWriter("timing.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="Timings")
    ws = writer.sheets["Timings"]

    if len(df) > 0:
        ws.conditional_formatting.add(
            f"D2:D{len(df) + 1}",
            ColorScaleRule(
                start_type="min", start_color="63BE7B",  # Fastest: green
                end_type="max", end_color="F8696B",      # Slowest: red
            ),
        )