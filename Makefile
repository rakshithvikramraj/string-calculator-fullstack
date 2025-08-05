# 🧮 String Calculator Fullstack Makefile
# Comprehensive development workflow automation
# Author: Rakshith Vikramraj

.PHONY: help install setup dev dev-backend dev-frontend test test-backend test-frontend build clean lint format check-deps stop

# Default target
.DEFAULT_GOAL := help

# Colors for output
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[0;33m
BLUE := \033[0;34m
PURPLE := \033[0;35m
CYAN := \033[0;36m
WHITE := \033[0;37m
RESET := \033[0m

# Project directories
BACKEND_DIR := backend
FRONTEND_DIR := frontend
VENV_DIR := .venv

##@ 🎯 Main Commands

help: ## 📚 Display this help message
	@echo "$(CYAN)🧮 String Calculator Fullstack Development$(RESET)"
	@echo "$(YELLOW)================================================$(RESET)"
	@awk 'BEGIN {FS = ":.*##"; printf "\n"} /^[a-zA-Z_0-9-]+:.*?##/ { printf "  $(GREEN)%-20s$(RESET) %s\n", $$1, $$2 } /^##@/ { printf "\n$(PURPLE)%s$(RESET)\n", substr($$0, 5) } ' $(MAKEFILE_LIST)
	@echo ""

install: ## 📦 Install all dependencies (backend + frontend)
	@echo "$(BLUE)📦 Installing all dependencies...$(RESET)"
	@$(MAKE) install-backend
	@$(MAKE) install-frontend
	@echo "$(GREEN)✅ All dependencies installed successfully!$(RESET)"

setup: install ## 🛠️  Complete project setup (install + environment)
	@echo "$(BLUE)🛠️  Setting up String Calculator project...$(RESET)"
	@echo "$(GREEN)✅ Project setup complete! Use 'make dev' to start development.$(RESET)"

dev: ## 🚀 Start both backend and frontend in development mode
	@echo "$(BLUE)🚀 Starting String Calculator fullstack application...$(RESET)"
	@echo "$(YELLOW)📝 Backend will run on: http://localhost:8000$(RESET)"
	@echo "$(YELLOW)📝 Frontend will run on: http://localhost:5173$(RESET)"
	@echo "$(YELLOW)📝 API Docs available at: http://localhost:8000/docs$(RESET)"
	@echo "$(CYAN)Press Ctrl+C to stop both servers$(RESET)"
	@$(MAKE) -j2 dev-backend dev-frontend

##@ 🐍 Backend Commands

install-backend: ## 📦 Install backend dependencies
	@echo "$(BLUE)📦 Installing backend dependencies...$(RESET)"
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "$(YELLOW)🔧 Creating virtual environment...$(RESET)"; \
		python -m venv $(VENV_DIR); \
	fi
	@echo "$(YELLOW)🔧 Installing Python packages...$(RESET)"
	@source $(VENV_DIR)/bin/activate && pip install --upgrade pip
	@source $(VENV_DIR)/bin/activate && pip install fastapi uvicorn httpx pytest pytest-asyncio
	@echo "$(GREEN)✅ Backend dependencies installed!$(RESET)"

dev-backend: ## 🐍 Start backend development server
	@echo "$(BLUE)🐍 Starting FastAPI backend server...$(RESET)"
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test-backend: ## 🧪 Run backend tests
	@echo "$(BLUE)🧪 Running backend tests...$(RESET)"
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && python -m pytest tests/ -v --tb=short
	@echo "$(GREEN)✅ Backend tests completed!$(RESET)"

test-backend-coverage: ## 📊 Run backend tests with coverage
	@echo "$(BLUE)📊 Running backend tests with coverage...$(RESET)"
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && pip install pytest-cov
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && python -m pytest tests/ --cov=app --cov-report=html --cov-report=term
	@echo "$(GREEN)✅ Coverage report generated in backend/htmlcov/$(RESET)"

lint-backend: ## 🔍 Lint backend code
	@echo "$(BLUE)🔍 Linting backend code...$(RESET)"
	@source $(VENV_DIR)/bin/activate && pip install flake8 black isort
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && flake8 app/ tests/ --max-line-length=88 --extend-ignore=E203,W503
	@echo "$(GREEN)✅ Backend linting completed!$(RESET)"

format-backend: ## 🎨 Format backend code
	@echo "$(BLUE)🎨 Formatting backend code...$(RESET)"
	@source $(VENV_DIR)/bin/activate && pip install black isort
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && black app/ tests/
	@source $(VENV_DIR)/bin/activate && cd $(BACKEND_DIR) && isort app/ tests/
	@echo "$(GREEN)✅ Backend code formatted!$(RESET)"

##@ ⚛️ Frontend Commands

install-frontend: ## 📦 Install frontend dependencies
	@echo "$(BLUE)📦 Installing frontend dependencies...$(RESET)"
	@cd $(FRONTEND_DIR) && npm install
	@echo "$(GREEN)✅ Frontend dependencies installed!$(RESET)"

dev-frontend: ## ⚛️ Start frontend development server
	@echo "$(BLUE)⚛️ Starting React frontend server...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run dev

test-frontend: ## 🧪 Run frontend tests
	@echo "$(BLUE)🧪 Running frontend tests...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run test -- --run
	@echo "$(GREEN)✅ Frontend tests completed!$(RESET)"

test-frontend-ui: ## 🎮 Run frontend tests with UI
	@echo "$(BLUE)🎮 Running frontend tests with UI...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run test:ui

test-frontend-coverage: ## 📊 Run frontend tests with coverage
	@echo "$(BLUE)📊 Running frontend tests with coverage...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run test -- --coverage
	@echo "$(GREEN)✅ Frontend coverage report generated!$(RESET)"

build-frontend: ## 🏗️ Build frontend for production
	@echo "$(BLUE)🏗️ Building frontend for production...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run build
	@echo "$(GREEN)✅ Frontend built successfully!$(RESET)"

lint-frontend: ## 🔍 Lint frontend code
	@echo "$(BLUE)🔍 Linting frontend code...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run lint
	@echo "$(GREEN)✅ Frontend linting completed!$(RESET)"

preview-frontend: ## 👀 Preview production build
	@echo "$(BLUE)👀 Starting frontend preview server...$(RESET)"
	@cd $(FRONTEND_DIR) && npm run preview

##@ 🧪 Testing Commands

test: ## 🧪 Run all tests (backend + frontend)
	@echo "$(BLUE)🧪 Running all tests...$(RESET)"
	@$(MAKE) test-backend
	@$(MAKE) test-frontend
	@echo "$(GREEN)✅ All tests completed successfully!$(RESET)"

test-coverage: ## 📊 Run all tests with coverage
	@echo "$(BLUE)📊 Running all tests with coverage...$(RESET)"
	@$(MAKE) test-backend-coverage
	@$(MAKE) test-frontend-coverage
	@echo "$(GREEN)✅ All coverage reports generated!$(RESET)"

##@ 🏗️ Build & Production Commands

build: ## 🏗️ Build entire application for production
	@echo "$(BLUE)🏗️ Building entire application...$(RESET)"
	@$(MAKE) build-frontend
	@echo "$(GREEN)✅ Application built successfully!$(RESET)"

##@ 🔧 Development Tools

lint: ## 🔍 Lint all code (backend + frontend)
	@echo "$(BLUE)🔍 Linting all code...$(RESET)"
	@$(MAKE) lint-backend
	@$(MAKE) lint-frontend
	@echo "$(GREEN)✅ All code linted successfully!$(RESET)"

format: ## 🎨 Format all code (backend + frontend)
	@echo "$(BLUE)🎨 Formatting all code...$(RESET)"
	@$(MAKE) format-backend
	@echo "$(GREEN)✅ All code formatted successfully!$(RESET)"

check-deps: ## 🔍 Check dependency status
	@echo "$(BLUE)🔍 Checking dependencies...$(RESET)"
	@echo "$(YELLOW)📦 Backend Dependencies:$(RESET)"
	@source $(VENV_DIR)/bin/activate && pip list | grep -E "(fastapi|uvicorn|pytest|httpx)"
	@echo "$(YELLOW)📦 Frontend Dependencies:$(RESET)"
	@cd $(FRONTEND_DIR) && npm list --depth=0 | grep -E "(react|vite|typescript|tailwindcss|vitest)"
	@echo "$(GREEN)✅ Dependency check completed!$(RESET)"

##@ 🧹 Cleanup Commands

clean: ## 🧹 Clean build artifacts and caches
	@echo "$(BLUE)🧹 Cleaning build artifacts...$(RESET)"
	@rm -rf $(BACKEND_DIR)/__pycache__
	@rm -rf $(BACKEND_DIR)/app/__pycache__
	@rm -rf $(BACKEND_DIR)/tests/__pycache__
	@rm -rf $(BACKEND_DIR)/.pytest_cache
	@rm -rf $(BACKEND_DIR)/htmlcov
	@rm -rf $(FRONTEND_DIR)/dist
	@rm -rf $(FRONTEND_DIR)/node_modules/.cache
	@echo "$(GREEN)✅ Cleanup completed!$(RESET)"

clean-all: clean ## 🧹 Clean everything including dependencies
	@echo "$(BLUE)🧹 Cleaning all dependencies...$(RESET)"
	@rm -rf $(VENV_DIR)
	@rm -rf $(FRONTEND_DIR)/node_modules
	@echo "$(GREEN)✅ Complete cleanup finished!$(RESET)"

##@ 🛑 Control Commands

stop: ## 🛑 Stop all running servers
	@echo "$(BLUE)🛑 Stopping all servers...$(RESET)"
	@pkill -f "uvicorn app.main:app" || true
	@pkill -f "vite" || true
	@echo "$(GREEN)✅ All servers stopped!$(RESET)"

##@ 📚 Information Commands

status: ## 📊 Show project status
	@echo "$(CYAN)📊 String Calculator Project Status$(RESET)"
	@echo "$(YELLOW)=====================================$(RESET)"
	@echo "$(GREEN)📁 Project Directory:$(RESET) $(PWD)"
	@echo "$(GREEN)🐍 Python Version:$(RESET) $(shell python --version 2>/dev/null || echo 'Not found')"
	@echo "$(GREEN)📦 Node Version:$(RESET) $(shell node --version 2>/dev/null || echo 'Not found')"
	@echo "$(GREEN)🔧 Virtual Environment:$(RESET) $(shell [ -d "$(VENV_DIR)" ] && echo 'Present' || echo 'Missing')"
	@echo "$(GREEN)📦 Frontend Dependencies:$(RESET) $(shell [ -d "$(FRONTEND_DIR)/node_modules" ] && echo 'Installed' || echo 'Missing')"
	@echo "$(YELLOW)=====================================$(RESET)"

info: ## ℹ️  Show project information
	@echo "$(CYAN)🧮 String Calculator Fullstack TDD Implementation$(RESET)"
	@echo "$(YELLOW)================================================$(RESET)"
	@echo "$(GREEN)🎯 Purpose:$(RESET) Fullstack String Calculator Kata with TDD"
	@echo "$(GREEN)🐍 Backend:$(RESET) Python FastAPI with comprehensive testing"
	@echo "$(GREEN)⚛️ Frontend:$(RESET) React TypeScript with TailwindCSS"
	@echo "$(GREEN)🧪 Testing:$(RESET) 53 backend tests + 6 frontend tests"
	@echo "$(GREEN)📚 Documentation:$(RESET) Comprehensive README with examples"
	@echo "$(YELLOW)================================================$(RESET)"
	@echo "$(BLUE)🚀 Quick Start: make dev$(RESET)"
	@echo "$(BLUE)📚 Help: make help$(RESET)"

##@ 🎯 Quick Development Workflows

quick-start: setup dev ## ⚡ Complete setup and start development
	@echo "$(GREEN)⚡ Quick start completed!$(RESET)"

demo: ## 🎪 Demo the application (build + start)
	@echo "$(BLUE)🎪 Preparing demo...$(RESET)"
	@$(MAKE) test
	@$(MAKE) dev
	@echo "$(GREEN)🎪 Demo ready! Visit http://localhost:5173$(RESET)"

ci: ## 🔄 Continuous Integration workflow (test + lint + build)
	@echo "$(BLUE)🔄 Running CI workflow...$(RESET)"
	@$(MAKE) test
	@$(MAKE) lint
	@$(MAKE) build
	@echo "$(GREEN)✅ CI workflow completed successfully!$(RESET)"

# Development server management with proper cleanup
dev-with-cleanup: ## 🚀 Start development with automatic cleanup
	@trap '$(MAKE) stop' EXIT; $(MAKE) dev
