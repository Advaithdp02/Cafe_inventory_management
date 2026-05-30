from flask import Blueprint, request, jsonify
from app.services.ai_service import AIService
import os

ai_bp = Blueprint(
    "ai",
    __name__,
    url_prefix="/inventory"
)

@ai_bp.post("/upload")
def upload_inventory_image():
    """
    Upload Inventory Image
    ---
    tags:
      - AI Inventory Recognition

    consumes:
      - multipart/form-data

    parameters:
      - name: image
        in: formData
        type: file
        required: true
        description: Image containing an inventory item

    responses:
      200:
        description: Inventory item identified successfully
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            item_name:
              type: string
              example: Coffee Beans
            quantity:
              type: integer
              example: 1

      400:
        description: Image not provided
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: false
            message:
              type: string
              example: Image is required
    """

    image = request.files.get("image")

    if not image:
        return jsonify({
            "success": False,
            "message": "Image is required"
        }), 400

    os.makedirs("uploads", exist_ok=True)

    path = f"uploads/{image.filename}"
    image.save(path)

    print("Saved:", path)
    print("Size:", os.path.getsize(path))

    inventory = AIService.process_image(path)

    return jsonify({
        "success": True,
        "item_name": inventory.item_name,
        "quantity": inventory.quantity
    })