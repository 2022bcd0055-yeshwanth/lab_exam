// Pipeline Name: batch2_bcd55
pipeline {
    agent any

    environment {
        AWS_ACCESS_KEY_ID = 'admin'
        AWS_SECRET_ACCESS_KEY = 'admin123'
    }

    stages {
        stage('Code Checkout') {
            steps {
                echo 'Checking out code from repository...'
                checkout scm
            }
        }

        stage('Dependency Installation') {
            steps {
                echo 'Installing Python dependencies...'
                sh '''
                python3 -m pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('DVC Pull') {
            steps {
                echo 'Pulling data from DVC remote (MinIO)...'
                sh 'dvc pull'
            }
        }

        stage('Model Training') {
            steps {
                echo 'Training the model...'
                sh 'python3 src/train.py'
            }
        }

        stage('Metrics Generation') {
            steps {
                echo 'Displaying generated metrics for 2022bcd0055...'
                sh 'cat outputs/metrics.json'
            }
        }
    }

    post {
        success {
            echo 'Pipeline batch2_bcd55 completed successfully!'
            archiveArtifacts artifacts: 'outputs/metrics.json', fingerprint: true
        }
        failure {
            echo 'Pipeline batch2_bcd55 failed!'
        }
        always {
            echo 'Cleaning up...'
            cleanWs()
        }
    }
}
