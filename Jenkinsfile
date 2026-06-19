pipeline {
    agent any

    stages {

        stage('clonar repositorio') {
            steps {
                git branch: 'main', url: 'https://github.com/romellriveramontero-pixel/Mini-p-gina-web.git'
            }
        }

        stage('restaurar dependencias') {
            steps {
                bat 'pip install -r requirements.txt'
            }
        }

        stage('ejecutar pruebas') {
            steps {
                bat 'pytest test_app.py -v'
            }
        }

        stage('publicar aplicación') {
            steps {
                bat 'python app.py &'
                echo 'publicada en http://127.0.0.1:5000'
            }
        }

    }

    post {
        success { echo 'pipeline completado exitosamente' }
        failure { echo 'pipeline falló' }
    }
}