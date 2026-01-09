#!/usr/bin/env python3
import aws_cdk as cdk
from sudoku_app_stack import SudokuAppStack

app = cdk.App()
SudokuAppStack(app, "SudokuAppStack", env=cdk.Environment(region="sa-east-1"))

app.synth()