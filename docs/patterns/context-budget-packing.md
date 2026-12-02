# Context Budget Packing

## Situation

A policy request has 100 budget units. Required instructions and the user request cost 90. Two optional passages cost 80 and 10.

## Apply the pattern

Count required sections first. Skip the 80-unit passage and keep the 10-unit passage. Return a packing error when the budget is below 90.

## Trade-off

Packing keeps requests within budget and can remove useful evidence. Measure which questions become unanswerable as the budget shrinks.

## Check the result

At budget 100, all required sections and the short passage survive. At 80, no request is assembled.
