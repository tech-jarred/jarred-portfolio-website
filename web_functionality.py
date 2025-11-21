from flask import Flask, session, render_template, request, redirect, url_for

# Main Website... Will handle all functionality.

def define_routes(app):
    '''
    The definition of every route and its functionality for the webpage.
    '''
    pass

def create_app():
    '''
    create_app initializes an instance of Flask application.
    Defines needed routes.
    Only needs to be run one time in main().
    '''
    return Flask(__name__)

def main():
    '''
    The main function.
    Initializes and runs application.
    '''
    # Create instance of application.
    app = create_app()

    # Set secret key.
    # load_dotenv() # Loads environment variables from .env into os.environ.get()
    app.secret_key = os.environ.get('SECRET_KEY', 'default')

    # Define routes.
    define_routes(app)

    # Run the application.
    app.run(debug = True) # Note: debug = True should only be used during development. When moved to production environment, this should be removed to remove security vulnerability.

# For development purposes. Allows you to run the application without switching to main.py.
if __name__ == '__main__':
    main()