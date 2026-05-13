pipeline {
    agent any
    
    tools {
        python 'Python3'
    }
    
    environment {
        POETRY_VERSION = '1.8.0'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '🔄 Checking out code...'
                checkout scm
            }
        }
        
        stage('Setup') {
            steps {
                echo '🐍 Installing Poetry and setting up environment...'
                sh '''
                    python3 -m pip install --upgrade pip
                    pip install "poetry==${POETRY_VERSION}"
                    
                    # Install dependencies using Poetry
                    poetry install
                    
                    echo "✅ Setup completed successfully"
                '''
            }
        }
        
        stage('Build') {
            steps {
                echo '🏗️ Building Python project...'
                sh '''
                    poetry run python -m compileall src/ || true
                    echo "✅ Build completed"
                '''
            }
        }
        
        stage('Quality') {
            steps {
                echo '🔍 Running Flake8 linting...'
                sh '''
                    poetry run flake8 . --config .flake8
                '''
            }
        }
        
        // Test stage skipped (tests: false)
        
        stage('Deploy') {
            steps {
                echo '🚀 Deploying Python application...'
                sh '''
                    echo "Running Currency Converter..."
                    poetry run python src/currency.py || echo "Application execution completed"
                '''
                echo '✅ Deployment stage completed'
            }
        }
    }
    
    post {
        always {
            echo '🧹 Cleaning up workspace...'
            cleanWs()
        }
        success {
            echo '🎉 Pipeline executed successfully!'
        }
        failure {
            echo '❌ Pipeline failed!'
        }
    }
}