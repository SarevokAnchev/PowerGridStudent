pipeline {
    agent any

    triggers {
        githubPush()
        pollSCM('H/15 * * * *')
    }

    stages {
        stage('Build') {
            steps {
                sh 'python3 -m venv venv'
                sh './venv/bin/python -m pip install -r requirements.txt'
            }
        }
        stage('Verification') {
            steps {
                sh './venv/bin/python -m compileall -q *.py test'
            }
        }
        stage('PyLint') {
            steps {
                // Publication du rapport et contrôle des erreurs bloquantes.
                sh './venv/bin/python -m pylint --exit-zero *.py test > pylint-report.txt'
                sh './venv/bin/python -m pylint --errors-only *.py test'
            }
            post {
                always {
                    archiveArtifacts artifacts: 'pylint-report.txt', allowEmptyArchive: false
                }
            }
        }
        stage('Test') {
            steps {
                sh 'rm -rf test-reports/'
                sh './venv/bin/python -m xmlrunner discover -s test -o test-reports/'
            }
            post {
                always {
                    junit '**/test-reports/*.xml'
                }
            }
        }
    }
}
