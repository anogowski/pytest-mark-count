Here are the steps on how to make a new release.

1. Create a `release-VERSION` branch from `upstream/main`.
2. Update `CHANGELOG.rst`.
3. Push the branch to `upstream`.
4. Once all tests pass, merge the PR.
5. Once the PR completes, create a Release with a new version tag on GitHub.
   Version should be in the form of "vx.y.z". ex: v1.0.9

The tag-triggered workflow tests Python 3.10 through 3.15 with pytest 9.0.2
and the latest pytest release before building distributions with `uv build`.