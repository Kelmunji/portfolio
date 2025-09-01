from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from models import db, ContactMessage
from utils.email_handler import send_contact_notification

api_bp = Blueprint('api', __name__)

@api_bp.route('/contact', methods=['POST'])
@cross_origin()
def contact():
    """Handle contact form submissions"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')
        
        if not all([name, email, message]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Create new contact message
        new_message = ContactMessage(
            name=name,
            email=email,
            message=message
        )
        
        db.session.add(new_message)
        db.session.commit()
        
        # Send email notification
        send_contact_notification(name, email, message)
        
        return jsonify({
            'message': 'Contact form submitted successfully',
            'id': new_message.id
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_bp.route('/messages', methods=['GET'])
def get_messages():
    """Get all contact messages (for admin purposes)"""
    try:
        messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
        return jsonify([msg.to_dict() for msg in messages]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/messages/<int:message_id>', methods=['PUT'])
def mark_as_read(message_id):
    """Mark a message as read"""
    try:
        message = ContactMessage.query.get_or_404(message_id)
        message.is_read = True
        db.session.commit()
        return jsonify({'message': 'Message marked as read'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500