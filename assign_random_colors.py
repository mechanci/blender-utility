import bpy
import random

def assign_random_color_material(obj):
    """Assign a new random-colored material to a mesh object."""
    if obj.type != 'MESH':
        return

    # Create a new material
    mat = bpy.data.materials.new(name=f"Mat_{obj.name}")
    mat.use_nodes = True

    # Access the Principled BSDF node
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        # Generate random color
        color = (random.random(), random.random(), random.random(), 1)
        bsdf.inputs["Base Color"].default_value = color

    # Assign the new material to the object
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def assign_colors_to_hierarchy(parent_obj):
    """Recursively assign random materials to the parent and all children."""
    assign_random_color_material(parent_obj)
    for child in parent_obj.children:
        assign_colors_to_hierarchy(child)


def main():
    # Choose the root object (select your engine model)
    selected = bpy.context.selected_objects
    if not selected:
        print("⚠️ Please select the root object of your model first.")
        return

    root_obj = selected[0]
    print(f"🎨 Assigning unique colors to hierarchy under: {root_obj.name}")

    # Assign random color materials recursively
    assign_colors_to_hierarchy(root_obj)

    print("✅ Done! Each object now has a unique material color.")


# Run the script
main()
