# Continuous integration

GitHub Actions runs on pushes to main/feature branches and pull requests targeting main.

- Python 3.12 dependency installation
- Python bytecode compilation
- Backend pytest suite
- Docker image build

Provider integration tests use local contract/normalization checks and do not call paid APIs. Live provider smoke tests require private account credentials and are not run in CI.
