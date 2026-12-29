import json
import subprocess
import unittest
import os
from tools import TestCMake

class TestBuild(TestCMake):
    
    def test_build_interdep(self):
        self.build_cmake("test_interdep")
    
    def test_default_project(self):
        self.build_cmake("test_default_project")
    
    def test_many_folders(self):
        self.build_cmake("test_many_folders")
    
    def test_many_folders_lib(self):
        self.build_cmake("test_many_folders_lib")
    
    def test_project_custom(self):
        self.build_cmake("test_project_custom")
    
    def test_register(self):
        self.build_cmake("test_register")
    
    def test_compile_commands(self):
        self.build_cmake("test_compile_commands")
        with open("test_compile_commands/build/compile_commands.json", encoding="utf-8") as f:
            sources = [os.path.basename(entry["file"]) for entry in json.load(f)]
        self.assertCountEqual(sources, ["app.cpp", "main.cpp"])

    def test_cmake_package(self):
        # Build project that contains a raw CMake package (microlog) inside components
        # and a non-abcmake CMake library (lib_exclamation). Ensures package auto-detection works.
        self.build_cmake("test_cmake_package")

    def test_interface(self):
        self.build_cmake("test_interface")

    def test_interface_link(self):
        # Test INTERFACE library linking to other components via target_link_components
        self.build_cmake("test_interface_link")

    def test_component_set(self):
        # Component set registers nested components for name-based linking
        self.build_cmake("test_component_set")

    def test_alias_link(self):
        # Parent CMake (no abcmake) links abcmake component via namespaced alias
        self.build_cmake("test_alias_link")


if __name__ == '__main__':
    unittest.main()
