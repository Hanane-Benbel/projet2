pipeline {
    agent any

    environment {
        // Identifiants Docker Hub (ID a creer dans Jenkins) -> DOCKERHUB_USR / DOCKERHUB_PSW
        DOCKERHUB   = credentials('dockerhub-credentials')
        IMAGE_NAME  = "${DOCKERHUB_USR}/flask-cicd-app"
        IMAGE_TAG   = "${BUILD_NUMBER}"
        CONTAINER   = "flask-app"
    }

    stages {
        stage('1. Recuperer le code (GitHub)') {
            steps {
                checkout scm
            }
        }

        stage('2. Installer les dependances') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('3. Tests unitaires') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'test-results.xml'
                }
            }
        }

        stage('4. Construire l image Docker') {
            steps {
                sh '''
                    docker build -t $IMAGE_NAME:$IMAGE_TAG -t $IMAGE_NAME:latest .
                '''
            }
        }

        stage('5. Publier sur Docker Hub') {
            steps {
                retry(3) {
                    sh '''
                        echo $DOCKERHUB_PSW | docker login -u $DOCKERHUB_USR --password-stdin
                        docker push $IMAGE_NAME:$IMAGE_TAG
                        docker push $IMAGE_NAME:latest
                    '''
                }
            }
        }

        stage('6. Recuperer l image depuis Docker Hub') {
            steps {
                sh '''
                    docker rmi $IMAGE_NAME:$IMAGE_TAG $IMAGE_NAME:latest || true
                    docker pull $IMAGE_NAME:$IMAGE_TAG
                '''
            }
        }
    //Ici, on passe de l'image Docker au conteneur Docker.
        stage('7. Deployer le conteneur') {
            steps {
                sh '''
                    docker rm -f $CONTAINER || true
                    docker run -d --name $CONTAINER -p 5000:5000 $IMAGE_NAME:$IMAGE_TAG
                '''
            }
        }
    //Parce que le fait qu'un conteneur soit démarré ne signifie pas forcément que l'application fonctionne correctement.
        stage('8. Verification automatique') {
            steps {
                sh '''
                    for i in 1 2 3 4 5 6 7 8 9 10; do
                        if docker exec $CONTAINER python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:5000/health').status==200 else 1)"; then
                            echo "Application OK"
                            exit 0
                        fi
                        echo "En attente de l'application ($i/10)..."
                        sleep 3
                    done
                    echo "Echec de la verification"
                    docker logs $CONTAINER
                    exit 1
                '''
            }
        }
    }

    post {
        always {
            sh 'docker logout || true'
        }
        success {
            echo "Deploiement reussi : http://localhost:5000"
        }
        failure {
            echo "Le pipeline a echoue."
        }
    }
}
