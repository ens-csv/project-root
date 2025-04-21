Combined example with Java Javadoc and Python Sphinx docs.

Java:
  mvn -f java-example/pom.xml javadoc:javadoc

Python:
  python -m pip install -r python-example/requirements.txt
  sphinx-build -b html python-example/docs python-example/docs/_build
