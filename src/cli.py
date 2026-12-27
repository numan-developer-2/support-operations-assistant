import sys
import click
from .config import POLICIES_DIR
from .policy_store import load_policies
from .retriever import Retriever
from .policy_qa import PolicyQA
from .orders import get_order_by_id

@click.group()
def cli():
    """EcoHome Haven Support CLI"""
    pass

@cli.command()
@click.argument("question")
def ask(question):
    """Ask a policy question"""
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    qa = PolicyQA(retriever)
    result = qa.ask(question)
    click.echo(result.answer)
    click.echo(f"(Status: {result.status}, Time: {result.response_time_ms:.2f}ms)")

@cli.command()
@click.argument("order_id")
def lookup(order_id):
    """Look up an order by ID"""
    res = get_order_by_id(order_id)
    if res["status"] == "success":
        click.echo(json.dumps(res["data"], indent=2))
    else:
        click.echo(res["message"])

if __name__ == "__main__":
    cli()
