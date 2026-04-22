
class File:
    def __init__(self, name):
        self.name = name
        self.content = ""
    
    def write(self, content):
        self.content = content
    
    def read(self):
        return self.content

class Directory:
    def __init__(self, name):
        self.name = name
        self.dirs = {}
        self.files = {}
    
    def get(self, path):
        if not path:
            return self
        parts = path.split("/", 1)
        first, rest = parts[0], parts[1] if len(parts) > 1 else ""
        if first in self.dirs:
            return self.dirs[first].get(rest)
        return None
    
    def mkdir(self, path):
        if not path:
            return self
        parts = path.split("/", 1)
        first, rest = parts[0], parts[1] if len(parts) > 1 else ""
        if first not in self.dirs:
            self.dirs[first] = Directory(first)
        if rest:
            return self.dirs[first].mkdir(rest)
        return self.dirs[first]
    
    def ls(self):
        return sorted(list(self.dirs.keys()) + list(self.files.keys()))
    
    def touch(self, path):
        if "/" in path:
            dir_path, name = path.rsplit("/", 1)
            parent = self.get(dir_path)
            if parent and name not in parent.files:
                parent.files[name] = File(name)
            return parent.files[name] if parent else None
        else:
            if path not in self.files:
                self.files[path] = File(path)
            return self.files[path]

class FileSystem:
    def __init__(self):
        self.root = Directory("")
    
    def mkdir(self, path):
        self.root.mkdir(path)
        print(f"Создана директория: {path}")
    
    def ls(self, path=""):
        dir = self.root.get(path) if path else self.root
        if dir:
            for item in dir.ls():
                print(f"  {item}/" if item in dir.dirs else f"  {item}")
        else:
            print(f"Директория не найдена: {path}")
    
    def write(self, path, content):
        file = self.root.touch(path)
        if file:
            file.write(content)
            print(f"Записан файл: {path}")
    
    def read(self, path):
        if "/" in path:
            dir_path, name = path.rsplit("/", 1)
            parent = self.root.get(dir_path)
            if parent and name in parent.files:
                print(f"Содержимое {path}:")
                print(parent.files[name].read())
                return
        else:
            if path in self.root.files:
                print(f"Содержимое {path}:")
                print(self.root.files[path].read())
                return
        print(f"Файл не найден: {path}")

if __name__ == "__main__":
    fs = FileSystem()
    
    fs.mkdir("aaa")
    fs.mkdir("aaa/bbb")
    fs.mkdir("aaa/ccc")
    fs.mkdir("aaa/bbb/ccc")
    
    print("\nls /:")
    fs.ls()
    
    print("\nls aaa:")
    fs.ls("aaa")
    
    print("\nls aaa/bbb:")
    fs.ls("aaa/bbb")
    
    fs.write("1.txt", "Hello World")
    fs.write("aaa/1.txt", "Hello from aaa")
    fs.write("aaa/bbb/1.txt", "Hello from bbb")
    
    print("\n")
    fs.read("1.txt")
    fs.read("aaa/1.txt")
    fs.read("aaa/bbb/1.txt")