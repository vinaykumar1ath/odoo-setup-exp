# Create the user named jwns during installing the OS
# Add the user to sudo group
# Properly setup networking to access it properly in office environment
# Create a way to SSH into the machine for future updates

sudo apt update && apt upgrade -y
sudo apt install curl
curl -fsSL https://get.docker.com/ | sudo sh
sudo usermod -a jwns -G docker
docker pull odoo:18 && docker pull postgresql:15
docker build -t odoo:jwns .

# Run the compose file


# Odoo setup guide
# 1. Create admin user and select language English(IN)
# 2. Install JWNS module
# 3. Setup gmail.com email domain alias
# 4. Select the default template
# 5. Setup the company (by typing GSTIN it automatically configures), and user details for admin (jwns-admin with the above company)
# 6. Add the incoming and outgoing email server. [only "outgoing" if doesnt need automatic lead creation]
# 7. Setup sales team and its alias [optional as its not required to generate leads through new emails]
# 8. Setup all dynamic pdf fields [already done in jwns_quotation_pdf_fields.xml]
# 9. Configure Whatspp server settings [may not be needed]

# Add products, and their PDFs
