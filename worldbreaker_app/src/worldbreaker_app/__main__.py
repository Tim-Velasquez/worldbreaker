"""Command-line interface."""
import click


@click.command()
@click.version_option()
def main() -> None:
    """World Breaker."""


if __name__ == "__main__":
    main(prog_name="worldbreaker_app")  # pragma: no cover
