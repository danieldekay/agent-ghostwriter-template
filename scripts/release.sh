#!/bin/bash

# Release script for semantic versioning
# Usage: ./scripts/release.sh [major|minor|patch|prerelease] [--dry-run]
#
# Examples:
#   ./scripts/release.sh patch           # 1.0.0 -> 1.0.1
#   ./scripts/release.sh minor           # 1.0.0 -> 1.1.0
#   ./scripts/release.sh major           # 1.0.0 -> 2.0.0
#   ./scripts/release.sh prerelease      # 1.0.0 -> 1.0.1-alpha.1
#   ./scripts/release.sh patch --dry-run # Show what would happen

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYPROJECT_FILE="$PROJECT_ROOT/pyproject.toml"

# Functions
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

show_help() {
    cat << EOF
Release Script for Agent Ghostwriter

USAGE:
    $0 [VERSION_TYPE] [OPTIONS]

VERSION_TYPES:
    major       Increment major version (X.0.0)
    minor       Increment minor version (0.X.0)
    patch       Increment patch version (0.0.X)
    prerelease  Increment prerelease version (0.0.0-alpha.X)

OPTIONS:
    --dry-run   Show what would happen without making changes
    --help      Show this help message

EXAMPLES:
    $0 patch                    # 1.0.0 -> 1.0.1
    $0 minor                    # 1.0.0 -> 1.1.0
    $0 major                    # 1.0.0 -> 2.0.0
    $0 prerelease               # 1.0.0 -> 1.0.1-alpha.1
    $0 patch --dry-run          # Preview patch release

REQUIREMENTS:
    - Git repository with clean working directory
    - Poetry for Python dependency management
    - All tests passing before release

EOF
}

get_current_version() {
    if [[ ! -f "$PYPROJECT_FILE" ]]; then
        log_error "pyproject.toml not found at $PYPROJECT_FILE"
        exit 1
    fi
    
    grep '^version = ' "$PYPROJECT_FILE" | sed 's/version = "\(.*\)"/\1/'
}

parse_version() {
    local version="$1"
    
    # Extract version parts using regex
    if [[ $version =~ ^([0-9]+)\.([0-9]+)\.([0-9]+)(-([a-zA-Z]+)\.([0-9]+))?$ ]]; then
        MAJOR=${BASH_REMATCH[1]}
        MINOR=${BASH_REMATCH[2]}
        PATCH=${BASH_REMATCH[3]}
        PRERELEASE_TYPE=${BASH_REMATCH[5]}
        PRERELEASE_NUM=${BASH_REMATCH[6]}
    else
        log_error "Invalid version format: $version"
        log_error "Expected format: X.Y.Z or X.Y.Z-type.N"
        exit 1
    fi
}

increment_version() {
    local version_type="$1"
    local current_version="$2"
    
    parse_version "$current_version"
    
    case "$version_type" in
        major)
            MAJOR=$((MAJOR + 1))
            MINOR=0
            PATCH=0
            PRERELEASE_TYPE=""
            PRERELEASE_NUM=""
            ;;
        minor)
            MINOR=$((MINOR + 1))
            PATCH=0
            PRERELEASE_TYPE=""
            PRERELEASE_NUM=""
            ;;
        patch)
            PATCH=$((PATCH + 1))
            PRERELEASE_TYPE=""
            PRERELEASE_NUM=""
            ;;
        prerelease)
            if [[ -n "$PRERELEASE_TYPE" ]]; then
                # Increment existing prerelease
                PRERELEASE_NUM=$((PRERELEASE_NUM + 1))
            else
                # Create new prerelease
                PATCH=$((PATCH + 1))
                PRERELEASE_TYPE="alpha"
                PRERELEASE_NUM=1
            fi
            ;;
        *)
            log_error "Unknown version type: $version_type"
            log_error "Use: major, minor, patch, or prerelease"
            exit 1
            ;;
    esac
    
    # Construct new version
    if [[ -n "$PRERELEASE_TYPE" ]]; then
        echo "${MAJOR}.${MINOR}.${PATCH}-${PRERELEASE_TYPE}.${PRERELEASE_NUM}"
    else
        echo "${MAJOR}.${MINOR}.${PATCH}"
    fi
}

check_prerequisites() {
    log_info "Checking prerequisites..."
    
    # Check if we're in a git repository
    if ! git rev-parse --git-dir > /dev/null 2>&1; then
        log_error "Not in a Git repository"
        exit 1
    fi
    
    # Check if working directory is clean
    if [[ -n $(git status --porcelain) ]]; then
        log_error "Working directory is not clean. Please commit or stash changes."
        git status --short
        exit 1
    fi
    
    # Check if Poetry is available
    if ! command -v poetry > /dev/null 2>&1; then
        log_error "Poetry is not installed or not in PATH"
        exit 1
    fi
    
    # Check if we're on the main/master branch
    current_branch=$(git branch --show-current)
    if [[ "$current_branch" != "main" && "$current_branch" != "master" ]]; then
        log_warning "You are on branch '$current_branch', not main/master"
        read -p "Continue anyway? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            log_info "Release cancelled"
            exit 0
        fi
    fi
    
    log_success "Prerequisites check passed"
}

run_tests() {
    log_info "Running tests..."
    
    if ! poetry run pytest -v --tb=short; then
        log_error "Tests failed. Please fix issues before releasing."
        exit 1
    fi
    
    log_success "All tests passed"
}

update_version_in_files() {
    local new_version="$1"
    local dry_run="$2"
    
    log_info "Updating version to $new_version in project files..."
    
    if [[ "$dry_run" == "true" ]]; then
        log_info "[DRY RUN] Would update pyproject.toml version to $new_version"
    else
        # Update pyproject.toml
        sed -i.bak "s/^version = \".*\"/version = \"$new_version\"/" "$PYPROJECT_FILE"
        rm "$PYPROJECT_FILE.bak"
        log_success "Updated pyproject.toml"
    fi
}

create_release_commit() {
    local new_version="$1"
    local dry_run="$2"
    
    if [[ "$dry_run" == "true" ]]; then
        log_info "[DRY RUN] Would create commit: 'chore: release v$new_version'"
        log_info "[DRY RUN] Would create tag: 'v$new_version'"
        return
    fi
    
    log_info "Creating release commit..."
    
    git add "$PYPROJECT_FILE"
    git commit -m "chore: release v$new_version"
    
    log_info "Creating release tag..."
    git tag -a "v$new_version" -m "Release v$new_version"
    
    log_success "Created commit and tag for v$new_version"
}

show_release_summary() {
    local current_version="$1"
    local new_version="$2"
    local dry_run="$3"
    
    echo
    log_info "Release Summary:"
    echo "  Current version: $current_version"
    echo "  New version:     $new_version"
    echo "  Dry run:         $dry_run"
    echo
    
    if [[ "$dry_run" == "false" ]]; then
        log_success "Release completed successfully!"
        echo
        log_info "Next steps:"
        echo "  1. Push to remote: git push origin $(git branch --show-current) --tags"
        echo "  2. Create GitHub release from tag v$new_version"
        echo "  3. Publish to PyPI: poetry publish --build"
    fi
}

main() {
    local version_type=""
    local dry_run="false"
    
    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            major|minor|patch|prerelease)
                version_type="$1"
                shift
                ;;
            --dry-run)
                dry_run="true"
                shift
                ;;
            --help|-h)
                show_help
                exit 0
                ;;
            *)
                log_error "Unknown argument: $1"
                show_help
                exit 1
                ;;
        esac
    done
    
    # Validate arguments
    if [[ -z "$version_type" ]]; then
        log_error "Version type is required"
        show_help
        exit 1
    fi
    
    # Get current version
    current_version=$(get_current_version)
    if [[ -z "$current_version" ]]; then
        log_error "Could not determine current version from pyproject.toml"
        exit 1
    fi
    
    log_info "Current version: $current_version"
    
    # Calculate new version
    new_version=$(increment_version "$version_type" "$current_version")
    log_info "New version: $new_version"
    
    # Run checks (skip for dry run)
    if [[ "$dry_run" == "false" ]]; then
        check_prerequisites
        run_tests
    else
        log_info "[DRY RUN] Skipping prerequisite checks and tests"
    fi
    
    # Confirm release
    if [[ "$dry_run" == "false" ]]; then
        echo
        read -p "Create release v$new_version? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            log_info "Release cancelled"
            exit 0
        fi
    fi
    
    # Perform release
    update_version_in_files "$new_version" "$dry_run"
    create_release_commit "$new_version" "$dry_run"
    
    # Show summary
    show_release_summary "$current_version" "$new_version" "$dry_run"
}

# Run main function with all arguments
main "$@"
