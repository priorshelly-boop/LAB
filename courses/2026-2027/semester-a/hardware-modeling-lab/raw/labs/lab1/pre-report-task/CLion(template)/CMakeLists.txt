cmake_minimum_required(VERSION 4.2)
project(CLion C)	# CLion is the name of the project directory

#set(CMAKE_CXX_STANDARD 20)	# set the C++ cmake version
set(CMAKE_C_STANDARD 11)	# set the C cmake version

# 1. Automatically find all .cpp and .h files in this folder and all subfolders
file(GLOB_RECURSE SOURCE_FILES
  "HLM/*.c"
	"HLM/source/*.c" 
	"HLM/header/*.h" 
	"HLM/lib/*.h"
)

# 2. Tell CMake where to look for header files during compilation
include_directories(
		${CMAKE_CURRENT_SOURCE_DIR}/HLM/header
		${CMAKE_CURRENT_SOURCE_DIR}/HLM/lib
)

# 3. Create the executable using the automatically gathered files
add_executable(CLion ${SOURCE_FILES})
