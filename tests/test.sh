#!/bin/bash

mkdir -p /logs/verifier

# pytest and pytest-json-ctrf are baked into environment/Dockerfile — nothing installed here.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
