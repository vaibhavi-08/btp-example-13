pipeline {
    agent any

    environment {
        // Keeps the virtual environment inside the project directory
        POETRY_VIRTUALENVS_IN_PROJECT = 'true'
        PATH = "$HOME/.local/bin:$PATH"
    }

    stages {
        stage('Checkout') {
            steps {
                // Pulls from the SCM configured in the Jenkins Job
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                script {
                    echo 'Ensuring Poetry is installed and setting up dependencies...'
                    sh """
                        if ! command -v poetry &> /dev/null; then
                            curl -sSL https://install.python-poetry.org | python3 -
                        fi
                        poetry install
                    """
                }
            }
        }

        stage('Quality') {
            steps {
                script {
                    echo 'Running Flake8 linting check...'
                    // Flake8 is true, Black is false
                    sh "poetry run flake8 ."
                }
            }
        }

        stage('Build') {
            steps {
                script {
                    echo 'Building distribution artifacts with Poetry...'
                    sh "poetry build"
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    // Tests are set to false in your configuration
                    echo 'Tests are disabled. Skipping...'
                }
            }
        }

        stage('Deploy') {
            steps {
                script {
                    echo 'Archiving build artifacts...'
                    // Archives the .whl and .tar.gz files created by poetry build
                    archiveArtifacts artifacts: 'dist/*', fingerprint: true
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline successful: Quality checks and Build passed.'
        }
        failure {
            echo 'Pipeline failed: Check Flake8 output or Build logs.'
        }
        always {
            echo 'Cleaning up workspace...'
            // Optional: delete .venv to save space on the Ubuntu agent
            // sh "rm -rf .venv"
        }
    }
}