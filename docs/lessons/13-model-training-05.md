# Deployment and Routing

**Lesson ID:** `13-model-training-05`

## Objective

Design containers, serverless endpoints, Kubernetes, autoscaling, routing, fallbacks, regional placement, and disaster recovery.

## Read

- Primary: [Deployment and Routing](../books/11-training-serving-and-ai-operations/05-deployment-and-routing.md)

## Core concepts

- [containers](../concepts/cards/containers.md)
- [autoscaling](../concepts/cards/autoscaling.md)
- [model routing](../concepts/cards/model-routing.md)

## Exercise

Write two routes for a synthetic request. Mark the hosted route prohibited for one data class and test that it cannot be selected even when it is cheaper.

## Practice

- [Run the matching lab](../labs/1105-deployment-and-routing.md).

## Check yourself

1. The hosted route is unavailable. What must be true before sending the same request to a fallback?
2. When would a manual route be acceptable?
3. How would you verify a rollback?

??? question "Answer guidance"
    1. The fallback must satisfy the request's data, authorization, and minimum quality rules.
    2. When the workflow can wait and an accountable reviewer can provide service within the allowed time.
    3. Pin the earlier revision and replay a known request through the actual release path.
