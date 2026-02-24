from nucleation import Schematic

def generate_schematic(args: dict) -> Schematic:
    schem = Schematic('test')
    schem.set_block(0, 0, 0, "minecraft:redstone_block")
    return schem