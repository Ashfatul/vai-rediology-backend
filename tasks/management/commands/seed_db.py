import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.timezone import now
from datetime import timedelta
from tasks.models import Task
from annotations.models import Image, Annotation

class Command(BaseCommand):
    help = 'Wipes the database and seeds it with demo data.'

    def handle(self, *args, **options):
        self.stdout.write('Wiping database...')
        User.objects.all().delete() # Cascade deletes tasks, images, annotations
        
        self.stdout.write('Creating demo user...')
        user = User.objects.create_user(
            username='demo',
            email='demo@example.com',
            password='password123',
            first_name='Demo',
            last_name='User'
        )
        user.is_staff = True
        user.is_superuser = True
        user.save()
        
        self.stdout.write('Creating demo tasks...')
        today = now().date()
        
        tasks_data = [
            # Today's Tasks
            {
                'title': 'Review Thoracic CT Scan',
                'description': 'Evaluate bilateral lung fields for ground-glass opacities.',
                'status': 'TODO',
                'priority': 'HIGH',
                'due_date': today,
                'tags': ['CT', 'Thoracic'],
                'order': 0,
            },
            {
                'title': 'Brain MRI Annotation',
                'description': 'Annotate primary lesion boundaries in the sagittal view.',
                'status': 'IN_PROGRESS',
                'priority': 'HIGH',
                'due_date': today,
                'tags': ['MRI', 'Neurology'],
                'order': 0,
            },
            {
                'title': 'Calibrate Ultrasound Probe',
                'description': 'Perform bi-weekly routine system calibration and updates.',
                'status': 'TODO',
                'priority': 'LOW',
                'due_date': today,
                'tags': ['Maintenance'],
                'order': 2,
            },
            {
                'title': 'Sign-off Radiology Report #421',
                'description': 'Review and finalize senior radiologist comments on case #421.',
                'status': 'DONE',
                'priority': 'MEDIUM',
                'due_date': today,
                'tags': ['Reporting'],
                'order': 0,
            },
            {
                'title': 'Pelvic X-Ray Review',
                'description': 'Check for alignment issues in post-op follow up scan.',
                'status': 'TODO',
                'priority': 'MEDIUM',
                'due_date': today,
                'tags': ['X-Ray', 'Orthopedic'],
                'order': 1,
            },
            
            # Yesterday's Tasks
            {
                'title': 'Emergency Abdominal CT',
                'description': 'Urgent review for suspected acute appendicitis.',
                'status': 'DONE',
                'priority': 'HIGH',
                'due_date': today - timedelta(days=1),
                'tags': ['CT', 'Abdomen', 'Emergency'],
                'order': 0,
            },
            {
                'title': 'Routine Chest X-Ray Check',
                'description': 'Annual health checkup follow-up.',
                'status': 'DONE',
                'priority': 'LOW',
                'due_date': today - timedelta(days=1),
                'tags': ['X-Ray', 'Routine'],
                'order': 1,
            },
            
            # Tomorrow's Tasks
            {
                'title': 'Spine MRI Scan Analysis',
                'description': 'Analyze cervical and lumbar regions for disc herniation.',
                'status': 'TODO',
                'priority': 'HIGH',
                'due_date': today + timedelta(days=1),
                'tags': ['MRI', 'Spine'],
                'order': 0,
            },
            {
                'title': 'Pediatric Echo Review',
                'description': 'Evaluate congenital structural anomalies.',
                'status': 'TODO',
                'priority': 'MEDIUM',
                'due_date': today + timedelta(days=1),
                'tags': ['Ultrasound', 'Pediatric'],
                'order': 1,
            },
            
            # Day after Tomorrow Tasks
            {
                'title': 'Equipment Audit Preparation',
                'description': 'Inventory check of all active imaging stations and licensing.',
                'status': 'TODO',
                'priority': 'LOW',
                'due_date': today + timedelta(days=2),
                'tags': ['Audit', 'Admin'],
                'order': 0,
            }
        ]
        
        for task_item in tasks_data:
            Task.objects.create(user=user, **task_item)
            
        self.stdout.write('Creating demo images & annotations...')
        # Setup media directory paths
        backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        media_dir = os.path.join(backend_dir, 'media')
        images_dir = os.path.join(media_dir, 'images')
        os.makedirs(images_dir, exist_ok=True)
        
        # Simple 1x1 transparent PNG bytes for fallback if files are missing
        png_bytes = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x01\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
        
        img1_name = '2026-03-01_21-45.png'
        img2_name = 'Screenshot_2026-06-27_22-39-58.png'
        
        img1_path = os.path.join(images_dir, img1_name)
        img2_path = os.path.join(images_dir, img2_name)
        
        if not os.path.exists(img1_path):
            with open(img1_path, 'wb') as f:
                f.write(png_bytes)
        if not os.path.exists(img2_path):
            with open(img2_path, 'wb') as f:
                f.write(png_bytes)
                
        # Save to database
        db_img1 = Image.objects.create(user=user, image=f'images/{img1_name}', name='Chest X-Ray - Case 101')
        db_img2 = Image.objects.create(user=user, image=f'images/{img2_name}', name='Knee MRI - Case 204')
        
        # Seed custom color encoded annotations!
        Annotation.objects.create(
            image=db_img1,
            points=[{"x": 100, "y": 100}, {"x": 250, "y": 100}, {"x": 200, "y": 250}, {"x": 80, "y": 200}],
            label='Pleural Effusion|#f43f5e'
        )
        Annotation.objects.create(
            image=db_img1,
            points=[{"x": 300, "y": 250}, {"x": 450, "y": 280}, {"x": 400, "y": 420}, {"x": 280, "y": 380}],
            label='Cardiomegaly|#8b5cf6'
        )
        Annotation.objects.create(
            image=db_img2,
            points=[{"x": 120, "y": 150}, {"x": 280, "y": 180}, {"x": 220, "y": 300}],
            label='Meniscus Tear|#f59e0b'
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully wiped and seeded database!'))
