# CronRunner

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Build](https://img.shields.io/badge/build-passing-brightgreen.svg) ![PRs](https://img.shields.io/badge/PRs-welcome-orange.svg) ![Maintained](https://img.shields.io/badge/maintained-yes-cyan.svg) ![Platform](https://img.shields.io/badge/platform-cross-platform-purple.svg)

A self-contained scheduler that runs jobs from a simple YAML file with logging.

## About

A self-contained scheduler that runs jobs from a simple YAML file with logging.

## Features

- Fast, dependency-free core
- Clean command line interface with sensible defaults
- Configurable via flags or a JSON config file
- Careful error handling with typed failures
- Unit tested core with CI ready to wire up

## Install

```bash
git clone https://github.com/naammd517/cronrunner.git
cd cronrunner
```

## Usage

```bash
cronrunner --help

cronrunner run -o ./out -v
```

## License

MIT. See [LICENSE](LICENSE) for details.

## Support

Found a bug or have an idea? Open an issue. Pull requests are always welcome.