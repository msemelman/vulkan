"""Hatchling build hook for compiling Vulkan CFFI bindings."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import Any

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class CustomBuildHook(BuildHookInterface):
    """Custom build hook to compile Vulkan CFFI bindings before packaging."""

    PLUGIN_NAME = 'custom'

    def initialize(self, version: str, build_data: dict[str, Any]) -> None:
        """
        Initialize the build hook and compile Vulkan bindings.

        This hook runs the vulkan_build.py script to compile the CFFI bindings
        before the package is built.

        Parameters
        ----------
        version : str
            The version being built
        build_data : dict[str, Any]
            Build metadata dictionary
        """
        print("Running Vulkan CFFI compilation before packaging...")
        
        # Get the project root directory
        project_root = Path(self.root)
        vulkan_build_script = project_root / "vulkan" / "vulkan_build.py"
        
        if not vulkan_build_script.exists():
            raise FileNotFoundError(f"Vulkan build script not found: {vulkan_build_script}")
        
        try:
            # Run the vulkan build script
            result = subprocess.run(
                [sys.executable, str(vulkan_build_script)],
                check=True,
                capture_output=True,
                text=True,
                cwd=str(project_root)
            )
            print("Vulkan CFFI bindings compiled successfully.")
            if result.stdout:
                print(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Error compiling Vulkan bindings: {e}")
            if e.stderr:
                print(f"Error output: {e.stderr}")
            raise
