pipeline {
    agent any

    stages {

        stage('Setup Environment') {
            steps {
                sh '''
                    # Install Python and required system packages
                    apt-get update
                    apt-get install -y python3 python3-pip python3-venv
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Linting') {
            steps {
                sh '''
                    . venv/bin/activate
                    # Fail build on linting errors
                    ruff check .
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest tests/
                '''
            }
        }
    }
}
