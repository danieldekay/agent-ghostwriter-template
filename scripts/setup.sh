#!/bin/bash

# Template Setup Script
# Run this script after cloning the template to set up your new project

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

show_banner() {
    echo -e "${BLUE}"
    cat << 'EOF'
    ___                     __     ________               __            __              
   /   |  ____ ____  ____  / /_   / ____/ /_  ____  _____/ /__      __ _____(_)____ _____ 
  / /| | / __ `/ _ \/ __ \/ __/  / / __/ __ \/ __ \/ ___/ __/ | /| / / / ___/ / ___/ ___/
 / ___ |/ /_/ /  __/ / / / /_   / /_/ / / / / /_/ (__  ) /__ | |/ |/ / / /  / / /  (__  ) 
/_/  |_|\__, /\___/_/ /_/\__/   \____/_/ /_/\____/____/\__/  |__/|__/ /_/  /_/_/  /____/  
       /____/                                                                            
                                Template Setup
EOF
    echo -e "${NC}"
}

check_prerequisites() {
    log_info "Checking prerequisites..."
    
    # Check Python version
    if ! command -v python3 > /dev/null 2>&1; then
        log_error "Python 3 is required but not installed"
        exit 1
    fi
    
    local python_version=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
    if [[ $(echo "$python_version >= 3.12" | bc) -eq 0 ]]; then
        log_warning "Python 3.12+ recommended, found $python_version"
    fi
    
    # Check Poetry
    if ! command -v poetry > /dev/null 2>&1; then
        log_error "Poetry is required but not installed"
        log_info "Install Poetry: curl -sSL https://install.python-poetry.org | python3 -"
        exit 1
    fi
    
    # Check Git
    if ! command -v git > /dev/null 2>&1; then
        log_error "Git is required but not installed"
        exit 1
    fi
    
    log_success "Prerequisites check passed"
}

setup_project() {
    log_info "Setting up project..."
    
    # Copy environment template if it doesn't exist
    if [[ ! -f ".env" && -f ".env.template" ]]; then
        cp .env.template .env
        log_success "Created .env file from template"
        log_warning "Please edit .env file with your project-specific values"
    fi
    
    # Initialize git if not already a repository
    if [[ ! -d ".git" ]]; then
        git init
        log_success "Initialized Git repository"
    fi
    
    # Install dependencies
    log_info "Installing dependencies with Poetry..."
    if poetry install; then
        log_success "Dependencies installed successfully"
    else
        log_error "Failed to install dependencies"
        exit 1
    fi
}

customize_project() {
    log_info "Project customization options:"
    
    echo
    read -p "Enter project name (current: agent-ghostwriter): " project_name
    read -p "Enter project description: " project_description
    read -p "Enter author name: " author_name
    read -p "Enter author email: " author_email
    read -p "Enter GitHub username: " github_username
    read -p "Enter repository name: " repo_name
    
    # Update pyproject.toml if values provided
    if [[ -n "$project_name" ]]; then
        sed -i.bak "s/name = \"agent-ghostwriter\"/name = \"$project_name\"/" pyproject.toml
        rm pyproject.toml.bak
        log_success "Updated project name"
    fi
    
    if [[ -n "$project_description" ]]; then
        sed -i.bak "s/description = \".*\"/description = \"$project_description\"/" pyproject.toml
        rm pyproject.toml.bak
        log_success "Updated project description"
    fi
    
    if [[ -n "$author_name" && -n "$author_email" ]]; then
        sed -i.bak "s/authors = \[\".*\"\]/authors = [\"$author_name <$author_email>\"]/" pyproject.toml
        rm pyproject.toml.bak
        log_success "Updated author information"
    fi
    
    if [[ -n "$github_username" && -n "$repo_name" ]]; then
        local github_url="https://github.com/$github_username/$repo_name"
        sed -i.bak "s|homepage = \".*\"|homepage = \"$github_url\"|" pyproject.toml
        sed -i.bak "s|repository = \".*\"|repository = \"$github_url\"|" pyproject.toml
        rm pyproject.toml.bak
        log_success "Updated GitHub URLs"
    fi
}

run_initial_tests() {
    log_info "Running initial tests to verify setup..."
    
    if poetry run pytest -v --tb=short; then
        log_success "All tests passed! Setup is complete."
    else
        log_warning "Some tests failed. Please review and fix issues."
    fi
}

show_next_steps() {
    echo
    log_info "🎉 Template setup complete!"
    echo
    log_info "Next steps:"
    echo "  1. Edit .env file with your API keys and configuration"
    echo "  2. Review and customize pyproject.toml"
    echo "  3. Start developing your features in src/"
    echo "  4. Add your tests in tests/"
    echo "  5. Update README.md with your project information"
    echo
    log_info "Development commands:"
    echo "  poetry shell                    # Activate virtual environment"
    echo "  poetry run pytest -v           # Run tests"
    echo "  poetry run python -m your_pkg  # Run your application"
    echo "  ./scripts/release.sh patch     # Create a release"
    echo
    log_info "For more information, see TEMPLATE.md"
}

main() {
    show_banner
    
    # Check if we should run customization
    local customize="false"
    if [[ "${1:-}" == "--customize" ]]; then
        customize="true"
    fi
    
    check_prerequisites
    setup_project
    
    if [[ "$customize" == "true" ]]; then
        customize_project
    else
        log_info "Run './scripts/setup.sh --customize' to customize project details"
    fi
    
    run_initial_tests
    show_next_steps
}

# Run main function
main "$@"
