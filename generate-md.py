import json
from pathlib import Path

output_directory = Path("/mnt/SG4TB/repos/miku-plushies-wiki/")
output_file = "Crafting-Recipes.md"

# OPEN TRANSLATION FILE
with open('/mnt/SG4TB/repos/miku-plushies/miku-plushie/lang/en_us.json', 'r') as file:
    block_data = json.load(file)

# PLUSH BLOCK ID AND NAMES
block_values = {
    key.removeprefix("block.miku-plushie."): value.replace(" Plush" , "").strip()
    for key, value in block_data.items()
    if key.startswith("block.") 
    if key.__contains__("_plush")
}

# CHARACTER DESIGNER HANDLE
tooltip_values = {
    key.removeprefix("item.miku-plushie.").removesuffix(".tooltip") : value.removeprefix("§b§n")
    for key, value in block_data.items()
    if key.endswith(".tooltip")
}

plush_data = {
    key.removeprefix("entity.miku-plushie."): value
    for key, value in block_data.items()
    if key.startswith("entity.miku-plushie.")
}

#LOAD ARTIST'S SOCIALS FILE
with open('/mnt/SG4TB/repos/miku-plushies/src/main/resources/assets/miku-plushie/character-designers.json', 'r') as file:
    credits_data = json.load(file)

credits_values = {
    key : value
    for key, value in credits_data.items()
}

# HELPER METHODS
def plush_entry(name, block_id):
    plush_line_table = f"| <center>**{name}** <br/> ![](assets/blocks/{block_id}.png)<br/>Design By: [{tooltip_values[block_id]}]({credits_values[block_id]})</center> | ![](assets/recipes/miku-plushie_{block_id}.png) |"
    return plush_line_table

def table_start():
    return "| Block | Recipe |\n|---|---|"

def dropdown_start():
    return f"\n<details>\n<summary>{plush_name} Variants</summary>\n"

def dropdown_end():
    return "\n</details>\n"

output_lines = [table_start()]

# PLUSH LOOP
for plush_index, (plush_block_id, plush_name) in enumerate(plush_data.items()):
    variants = 0
    print(plush_block_id)
    variants_entries = []

    # VARIANT COUNT LOOP
    for (variant_block_id, variant_name) in block_values.items():

        # IS IT A VARIANT?
        if plush_block_id in variant_block_id:

            # IS IT NOT THE MAIN PLUSH?
            if not plush_block_id == variant_block_id:
                variants += 1

                # APPEND VARIANTS TO LIST IF ANY
                if variants != 0:
                    print(f" {variants} - {variant_block_id}")
                    variants_entries.append(plush_entry(variant_name, variant_block_id))

    # WRITE PLUSH ENTRY LINE
    main_plush_line = plush_entry(plush_name, plush_block_id)
    output_lines.append(main_plush_line)

    # WRITE SINGLE VARIANT DROPDOWN
    if variants == 1:
        output_lines.append(dropdown_start())
        output_lines.append(table_start())
        output_lines.append(variants_entries[0])
        output_lines.append(dropdown_end())
        output_lines.append(table_start())

    # WRITE MULTIPLE VARIANT DROPDOWN
    if variants > 1:
        for variant_index, variant_entry in enumerate(variants_entries):

            # START OF THE DROPDOWN
            if variant_index == 0:
                output_lines.append(dropdown_start())
                output_lines.append(table_start())

            # END OF THE DROPDOWN
            if variant_index == len(variants_entries)-1:

                # LAST DROPDOWN OF THE FILE
                if plush_index == len(plush_data)-1:
                    output_lines.append(variant_entry)
                    output_lines.append(dropdown_end())

                # REGULAR DROPDOWN
                else:
                    output_lines.append(variant_entry)
                    output_lines.append(dropdown_end())
                    output_lines.append(table_start())

            # WRITE DATA TO BE OUTPUT TO THE FILE
            else:
                output_lines.append(variant_entry)

# OUTPUT THE FILE
output_file_path = output_directory / output_file
output_file_path.write_text("\n".join(output_lines), encoding="utf-8")
