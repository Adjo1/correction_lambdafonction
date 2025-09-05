venv:
	echo "Creating a virtual environment..."
	python3 -m venv venv
	echo" Virtual environment created."

install:
	echo "Installing dependencies..."
	pip install -r src/requirements.txt

execute:
	echo "Starting the FastAPI server..."
	
