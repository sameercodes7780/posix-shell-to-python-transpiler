#!/bin/dash
# ==============================================================================
# demo01.sh
# This shell script demonstrates the, hopefully, correct translation from shell
# to python for the rest of subest 0 and part of subset 1
#
# Written by: Sameer Khan <sameer.khan7780@icloud.com>
# Date: 24-04-2026
# ==============================================================================

H=Hello
W=World
echo $H, $W

P1=race
P2=car
palindrome=$P1$P2
echo $palindrome
echo $P1$P2

# This is a comment

echo hello world # This is also a comment

echo "whats up danger" echo whats up danger

#This is a comment, meaning this echo shouldn't translate to print
# Neither should this one either. It ain't gonna print this either big man