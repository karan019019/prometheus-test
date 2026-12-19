#!/bin/bash

while:
    do
    curl http://35.232.189.177:5001/
    sleep $((RANDOM % 200))
done
