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
