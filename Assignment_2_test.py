# Assignment 2
# Refactor code
# -------------
# Not timed (good to get it back within 24 hours)
#
# An intern has provided the code below to update the version number
# within two different files.
# The intern has left and you need to review and improve the code before
# submitting to source control.
#
# Please do not be constrained by the existing code (i.e. you don't have
# to keep the same function names, structure)
# Aim for production quality 'best-practice/clean' code
#
# Original Requirements
# ---------------------
# A script in a build process needs to update the build version number in 2
# locations.
# - The version number will be in an environment variable "BuildNum"
# - The files to be modified will be under "$SourcePath/develop/global/src"
# directory
# - The "SConstruct" file has a line "point=123," (where 123
# (just an example) should be updated with the value of "BuildNum"
# Environment variable)
# - The "VERSION"file has a line "ADLMSDK_VERSION_POINT= 123" (where 123
# (just an example) should be updated with the value of "BuildNum"
# Environment variable)

# SCONSTRUCT file interesting lines
# config.version = Version(
# major=15,
# minor=0,
# point=6,
# patch=0
#)

import os
import re
import tempfile

def updateSconstruct(source_path, build_num):
    # Update the build number in the SConstruct file
    path = os.path.join(source_path, "develop", "global", "src", "SConstruct")
    pattern = r"(^\s*)point\s*=\s*\d+,"
    replacement = rf"\1point={build_num},"
    updatePathWithBuildNum(path = path, pattern = pattern, replacement = replacement)

    
# VERSION file interesting line
# ADLMSDK_VERSION_POINT=6
def updateVersion(source_path, build_num):
    # Update the build number in the VERSION file
    path = os.path.join(source_path, "develop", "global", "src", "VERSION")
    pattern = r"(^\s*)ADLMSDK_VERSION_POINT\s*=\s*\d+"
    replacement = rf"\1ADLMSDK_VERSION_POINT={build_num}"

    updatePathWithBuildNum(path = path, pattern = pattern, replacement = replacement)

def updatePathWithBuildNum(path, pattern, replacement):  
    directory = os.path.dirname(path)

    with open(path, "r") as fin, tempfile.NamedTemporaryFile(
        "w", delete=False, dir=directory
    ) as fout:
        for line in fin:
            fout.write(re.sub(pattern, replacement, line))

    os.replace(fout.name, path)

def main():
    for var in ("SourcePath", "BuildNum"):
        if var not in os.environ:
            raise RuntimeError(f"Missing environment variable: {var}")
        
    source_path = os.environ["SourcePath"]
    build_num = os.environ["BuildNum"]

    updateSconstruct(source_path, build_num)
    updateVersion(source_path, build_num)

def testSconstruct():
    with tempfile.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "develop", "global", "src")
        os.makedirs(base)

        sconstruct = os.path.join(base, "SConstruct")

        with open(sconstruct, "w") as f:
            f.write(
                "config.version = Version(\n"
                "major=0,\n"
                "minor=0,\n"
                "point=0,\n"
                "patch=0\n"
                ")\n"
                "testpoint=0,\n"
                "pointtest=0,\n"
            )

        updateSconstruct(tmp, "42")

        contents = open(sconstruct).read()
        assert "point=42," in contents
        assert "testpoint=0," in contents
        assert "pointtest=0," in contents

def testVersion():
    with tempfile.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "develop", "global", "src")
        os.makedirs(base)

        version = os.path.join(base, "VERSION")

        with open(version, "w") as f:
            f.write(
                "config.version = Version(\n"
                "major=0,\n"
                "minor=0,\n"
                "ADLMSDK_VERSION_POINT=0\n"
                "patch=0\n"
                ")\n"
                "ADLMSDK_VERSION_POINT_1=0,\n"
                "test_ADLMSDK_VERSION_POINT_1=0,\n"
            )

        updateVersion(tmp, "42")

        contents = open(version).read()
        assert "ADLMSDK_VERSION_POINT=42" in contents
        assert "ADLMSDK_VERSION_POINT_1=0," in contents
        assert "test_ADLMSDK_VERSION_POINT_1=0," in contents

if __name__ == "__main__":
    # Testing
    testSconstruct()
    testVersion()
