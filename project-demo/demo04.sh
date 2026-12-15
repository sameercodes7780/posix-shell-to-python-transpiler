#!/bin/dash
# ==============================================================================
# demo04.sh
# This shell script demonstrates the, hopefully, correct translation from shell
# to python for the last bits of subset 1 and the beginning of subset 2
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 28-04-2026
# ==============================================================================

touch test_file.txt
ls -l test_file.txt

for course in COMP1511 COMP1521 COMP2511 COMP2521 
do                                                
    echo $course                                  
    mkdir $course                                 
    chmod 700 $course                             
done

first_course=COMP1511
rm -r COMP1511
rm -rf $first_course

cut -d'|' -f-3 data

echo This program is: $0

file_name=$2
number_of_lines=$5

echo going to print the first $number_of_lines lines of $file_name