import os
import sys

sys.path.append("../")
from pullrequest import prartifact

def main():
    prartifact.get_modified_files("dummy")

if __name__ == "__main__":
    main()
