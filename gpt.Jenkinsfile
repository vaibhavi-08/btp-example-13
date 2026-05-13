pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                python3 -m venv venv
                . venv/bin/activate

                pip install --upgrade pip
                pip install poetry

                poetry install
                '''
            }
        }

        stage('Quality') {
            steps {
                sh '''
                . venv/bin/activate

                poetry run flake8 .
                '''
            }
        }

        stage('Build') {
            steps {
                sh '''
                . venv/bin/activate

                poetry run python setup.py build
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                . venv/bin/activate

                poetry run python -m unittest discover
                '''
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploy stage placeholder'
            }
        }
    }
}