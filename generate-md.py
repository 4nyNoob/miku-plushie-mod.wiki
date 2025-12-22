import json
from pathlib import Path

#
with open('/mnt/SG4TB/repos/miku-plushies/miku-plushie/lang/en_us.json', 'r') as file:
    block_data = json.load(file)

#PLUSH BLOCK NAMES
block_values = {
    key.removeprefix("block.miku-plushie."): value.replace("Plush" , "").strip()
    for key, value in block_data.items()
    if key.startswith("block.") 
    if key.__contains__("_plush")
}

#CHARACTER DESIGNER HANDLE
tooltip_values = [
    value.removeprefix("§b§n")
    for key, value in block_data.items()
    if key.endswith(".tooltip")
]

with open('/mnt/SG4TB/repos/miku-plushies/src/main/resources/assets/miku-plushie/credits.json', 'r') as file:
    credits_data = json.load(file)

credits_values = [
    value
    for key, value in credits_data.items()
]

output_directoty = Path("/mnt/SG4TB/repos/miku-plushies-wiki/miku-plushie-mod.wiki/")

#START OF THE FILE
lines = ["| Block | Recipe |\n|:---|---:|"]

for index, (block_id, block_name) in enumerate(block_values.items()):
    line = f"| **{block_name}** <br/> ![](/assets/blocks/{block_id}.png)<br/>Design By: [{tooltip_values[index]}]({credits_values[index]}) | ![](/assets/recipes/miku-plushie_{block_id}.png) |"
    lines.append(line)

output_file_path = output_directoty / "Crafting-Recipes.md"
output_file_path.write_text("\n".join(lines), encoding="utf-8")
