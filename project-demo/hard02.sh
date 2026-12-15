#!/bin/dash
# ==============================================================================
# hard02.sh
# This shell script tests a single aspect of translation, contaning shell code 
# which is likely to be mis-translated.
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 25-04-2026
# ==============================================================================

for class in COMP1511 COMP2041 COMP2521
do
    echo $class
done

echo "Enter your first and last name:"
read first_name last_name