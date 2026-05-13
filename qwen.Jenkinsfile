pipeline {
    agent any

    environment {
        PYTHON_VERSION = '3.9'
        POETRY_VERSION = '1.7.1'
        FLAKE8_CONFIG = '--max-line-length=88 --extend-ignore=E203,W503 --statistics --count'
    }

    stages {
        // Stage 1: Checkout source code from GitHub
        stage('Checkout') {
            steps {
                checkout scm
                echo "✅ Checked out repository: ${env.GIT_URL}"
                // Verify Poetry project files exist
                sh '''
                    echo "📁 Poetry project files:"
                    ls -la pyproject.toml poetry.lock 2>/dev/null || echo "❌ Missing Poetry config files"
                '''
            }
        }

        // Stage 2: Setup Python environment with Poetry
        stage('Setup') {
            steps {
                script {
                    sh """
                        # Install Poetry if not available on agent
                        if ! command -v poetry &> /dev/null; then
                            echo "📦 Installing Poetry ${POETRY_VERSION}..."
                            curl -sSL https://install.python-poetry.org | python${PYTHON_VERSION} - --version ${POETRY_VERSION}
                            export PATH="\$HOME/.local/bin:\$PATH"
                        fi
                        
                        # Configure Poetry to create virtualenv in project directory
                        poetry config virtualenvs.in-project true
                        
                        # Install dependencies from poetry.lock (exact versions for reproducibility)
                        echo "🔐 Installing dependencies via Poetry..."
                        poetry install --no-interaction --no-ansi
                        
                        # Ensure flake8 is available for quality checks (add to dev deps if missing)
                        echo "🔍 Ensuring flake8 is available..."
                        poetry run pip install flake8 2>/dev/null || poetry add --group dev flake8 2>/dev/null || true
                        
                        echo "✅ Poetry environment ready: .venv"
                    """
                }
            }
        }

        // Stage 3: Quality checks - flake8 linting (ENABLED) ✅
        stage('Quality') {
            steps {
                script {
                    sh """
                        echo "🔍 Running flake8 linting with config: ${FLAKE8_CONFIG}"
                        
                        # Run flake8 via Poetry-managed environment
                        poetry run flake8 . ${FLAKE8_CONFIG}
                        
                        echo "✅ flake8 quality check passed"
                    """
                }
            }
            post {
                always {
                    // Archive flake8 output for review (optional)
                    archiveArtifacts artifacts: 'flake8-report.txt', allowEmptyArchive: true, fingerprint: true
                }
                failure {
                    echo "❌ flake8 linting issues detected!"
                    echo "💡 Fix PEP 8/style issues locally and recommit"
                    echo "💡 Tip: Add a .flake8 or setup.cfg file to customize rules"
                }
            }
        }

        // Stage 4: Build - Validate Poetry config and compile Python
        stage('Build') {
            steps {
                script {
                    sh """
                        # Validate pyproject.toml syntax and poetry.lock consistency
                        echo "🔍 Validating pyproject.toml and poetry.lock..."
                        poetry check --lock
                        
                        # Compile all Python files to catch syntax errors early
                        echo "🔍 Validating Python syntax..."
                        poetry run python -m compileall -q .
                        
                        # Optional: Build wheel distribution (useful for later deployment)
                        # echo "📦 Building distribution package..."
                        # poetry build -f wheel
                        
                        echo "✅ Build completed: Project validated successfully"
                    """
                }
            }
        }

        // Stage 5: Test execution - SKIPPED per configuration
        // tests: "false" → Stage disabled (unittest noted for future enablement)
        /*
        stage('Test') {
            steps {
                script {
                    sh """
                        mkdir -p test-reports htmlcov
                        poetry run coverage run --source=. -m unittest discover \\
                            -s tests -p 'test*.py' -v
                        poetry run coverage xml -o test-reports/coverage.xml
                        poetry run coverage html -d htmlcov
                    """
                }
                post {
                    always {
                        junit testResults: 'test-reports/*.xml', allowEmptyResults: true
                        publishHTML target: [
                            allowMissing: true,
                            reportDir: 'htmlcov',
                            reportFiles: 'index.html',
                            reportName: 'Coverage Report'
                        ]
                    }
                }
            }
        }
        */

        // Stage 6: Deploy - SKIPPED per configuration
        // Dockerfile: "false" → No containerization configured
        /*
        stage('Deploy') {
            when {
                branch 'main'
            }
            steps {
                script {
                    echo "ℹ️ Deployment disabled - no Dockerfile configured"
                    // Future options for Poetry projects:
                    // - poetry build && poetry publish (PyPI)
                    // - poetry export -f requirements.txt + pip deploy
                    // - Add Docker stage when Dockerfile is available
                }
            }
        }
        */
    }

    post {
        always {
            // Cleanup workspace to free resources
            sh '''
                rm -rf .venv __pycache__ **/__pycache__ .pytest_cache build dist *.egg-info htmlcov test-reports
                find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
            '''
            echo "🧹 Workspace cleaned"
        }
        success {
            echo "🎉 Pipeline completed successfully!"
        }
        failure {
            echo "❌ Pipeline failed - check console output for details"
            // Optional: Add notification logic here
            // mail to: 'team@example.com', subject: "Build Failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}"
            // slackSend channel: '#builds', color: 'danger', message: "❌ Build failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}"
        }
    }
}