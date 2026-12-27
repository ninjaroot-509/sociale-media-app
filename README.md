# sociale-media-app

## Regression checks

The feed resolves categories by slug. The missing-category test isolates the queryset, so no existing SQLite database or user profile is needed.

In a clean Python 3.12 environment:

```sh
python -m pip install 'Django>=5.2,<5.3'
python -m unittest discover -s checks -v
```
