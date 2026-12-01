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
    command_to_run=None
    program_type=""
    if ("exe" in extensions):
        print("Running compiled C!")
        command_to_run=[str(subpath / "main.exe")]
        program_type="C"
    elif ("py" in extensions):
        print("Running python!")
        command_to_run=["python", str(subpath / "main.py")]
        program_type="Python"
    else:
        print("NO RUNNABLE FILE FOUND")
        print(filenames)
    if (command_to_run):
        starting_time = perf_counter()
        result = subprocess.run(command_to_run, capture_output=True, text=True)
        elapsed_millis = (perf_counter() - starting_time) * 1000
        output = result.stdout.strip()
        value=output.split(" ")[1]

        data["Problem ID"].append(problem_index)
        data["Program Type"].append(program_type)
        data["Answer"].append(value)
        data["Time (millis)"].append(elapsed_millis)
        print(output)
        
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