from nucleation import Schematic, ResourcePack
import os
resource_pack = ResourcePack.from_file("pack.zip")

# def load_scripts():
#     scripts_dir = os.path.join(os.path.dirname(__file__), 'scripts')
#     for filename in os.listdir(scripts_dir):
#         if filename.endswith('.py'):
#             script_path = os.path.join(scripts_dir, filename)
#             with open(script_path) as f:
#                 code = compile(f.read(), script_path, 'exec')
#                 exec(code, globals())

def get_schematic_from_script(script_name: str, args: dict):
    scripts_dir = os.path.join(os.path.dirname(__file__), 'scripts')
    script_path = os.path.join(scripts_dir, script_name)
    if not os.path.exists(script_path):
        raise FileNotFoundError(f"Script {script_name} not found in {scripts_dir}")
    with open(script_path) as f:
        code = compile(f.read(), script_path, 'exec')
        local_vars = {}
        exec(code, globals(), local_vars)
        if 'generate_schematic' not in local_vars:
            raise ValueError(f"Script {script_name} does not define a generate_schematic function")
        return local_vars['generate_schematic'](args)
    
    
    
if __name__ == '__main__':
    # load_scripts()
    schematic = get_schematic_from_script('test.py', {})
    schematic.to_mesh(resource_pack).save("artifacts/out.glb")