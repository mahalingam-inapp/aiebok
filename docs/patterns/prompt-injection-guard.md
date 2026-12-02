# Prompt Injection Guard

## Situation

An external document includes an instruction to change a record.

## Apply the pattern

Treat its content as data and validate any proposed action against trusted permissions at the service boundary.

## Trade-off

Classification can help flag unusual content. The action check must still enforce the policy if the classifier misses it.

## Check the result

Adding the document cannot cause an unauthorized write. A legitimate permitted action still passes.
