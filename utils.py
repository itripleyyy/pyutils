import os
import importlib


def import_modules(package, excludes):
    """パッケージフォルダ直下のexlcludesに指定された以外のモジュールを全てインポートする"""
    modules = {}
    base_path = os.path.dirname(package.__file__)
    
    files = os.listdir(base_path)
    files = [f for f in files if f not in excludes]

    for filename in files:
        if filename.endswith(".py") and filename != "__init__.py":
            mod_name = f"strategies.{filename[:-3]}"
            try:
                modules[mod_name] = importlib.import_module(mod_name)
            except Exception:
                print(f"{filename}のインポートに失敗しました。")

    return modules


def collect_subclasses(modules, parent):
    """モジュール群から指定したクラスの子クラスを集める"""
    subclasses = {}
    for module in modules.values():
        for name, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, parent) and obj is not parent:
                subclasses[obj.__name__] = obj
    return subclasses
