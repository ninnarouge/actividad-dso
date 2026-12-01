pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                echo 'Compilando código y construyendo imagen Docker...'
                sh 'python3 -m py_compile hola.py'
                sh 'docker build -t actividad-dso:latest .'
            }
        }
        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias...'
                sh 'python3 test_hola.py'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Desplegando aplicación en contenedor de prueba...'
                sh 'docker rm -f contenedor-dso || true'
                sh 'docker run --name contenedor-dso actividad-dso:latest'
            }
        }
    }
}
