# Lost & Found Portal

## Overview

A Django-based web application for managing lost and found items. The portal allows users to report lost items, register found items, and search through both categories to help reconnect people with their belongings. The system features categorized listings, detailed search functionality, and contact information management for item recovery.

## Recent Changes

**September 17, 2025** - Complete Lost & Found Portal Implementation:
- Created comprehensive Django models for Category, LostItem, and FoundItem
- Implemented full CRUD functionality with class-based and function-based views
- Built responsive Bootstrap-styled templates for all pages (home, listings, forms, details, search)
- Added advanced search functionality with multiple filter options
- Created custom CSS styling for enhanced user experience
- Set up proper URL routing and Django workflow configuration
- Applied database migrations and seeded initial categories
- Successfully deployed and tested the complete application

## User Preferences

Preferred communication style: Simple, everyday language.

## Project Architecture

### Web Framework
- **Django 5.2.6**: Chosen as the primary web framework for its robust ORM, built-in admin interface, and rapid development capabilities
- **MVT Pattern**: Follows Django's Model-View-Template architecture separating data models, business logic, and presentation layers

### Frontend Architecture
- **Server-Side Rendering**: Uses Django templates for HTML generation with server-side rendering
- **Bootstrap 5.3.0**: Provides responsive design and pre-built UI components for consistent styling
- **Bootstrap Icons 1.10.0**: Icon library for visual elements and user interface enhancement
- **Custom CSS**: Additional styling in `portal/static/portal/style.css` for brand-specific design elements

### Data Models
- **Category Model**: Manages item categorization with name and description fields
- **LostItem Model**: Stores lost item reports with status tracking (active, found, expired)
- **FoundItem Model**: Stores found item reports with status tracking (active, returned, expired)
- **Contact Information**: Integrated within item models for owner communication

### URL Routing
- **Main URLs**: Configured in `lostandfound/urls.py` with admin and portal app routing
- **Portal URLs**: Dedicated routing in `portal/urls.py` for all lost/found item operations
- **RESTful Structure**: Clean URL patterns for listing, detail views, and form submissions

### Views Architecture
- **Class-Based Views**: ListView for item listings with built-in pagination
- **DetailView**: Individual item display with full information
- **CreateView**: Form handling for new item submissions
- **Function-Based Views**: Custom views for home page and search functionality

### Forms and Validation
- **ModelForms**: Django forms tied directly to data models for consistent validation
- **Bootstrap Integration**: Form widgets styled with Bootstrap classes
- **Custom Validation**: Built-in Django validation with custom field requirements

### Search Functionality
- **Multi-Field Search**: Query across title, description, and additional info fields
- **Category Filtering**: Filter items by predefined categories
- **Location Filtering**: Search by location where items were lost or found
- **Combined Filters**: Multiple search criteria can be applied simultaneously

### Template System
- **Base Template**: Consistent navigation and layout across all pages
- **Template Inheritance**: Extends base template for code reusability
- **Responsive Design**: Mobile-first approach with Bootstrap grid system

### Static File Management
- **Django Static Files**: Built-in static file handling for CSS, JavaScript, and images
- **CDN Integration**: Bootstrap and icons served from CDN for performance

## External Dependencies

### Frontend Libraries
- **Bootstrap 5.3.0**: CSS framework for responsive design and UI components
- **Bootstrap Icons 1.10.0**: Icon library for visual elements

### Python Packages
- **Django 5.2.6**: Core web framework
- **Django ORM**: Database abstraction layer (configured for SQLite by default)

### Database
- **SQLite**: Default database for development (Django's built-in choice)
- **Django Migrations**: Database schema management and version control

### Deployment Configuration
- **ASGI/WSGI**: Application server interface configuration for deployment
- **Django Settings**: Environment-based configuration management

### Development Tools
- **Django Admin**: Built-in administration interface for data management
- **Django Management Commands**: Command-line tools via `manage.py`
- **Django Debug**: Development debugging tools (enabled in DEBUG mode)