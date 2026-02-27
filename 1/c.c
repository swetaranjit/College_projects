#include<stdio.h>
#include<conio.h>
#include<stdlib.h>
#include<string.h>
void menu();
void add();
void search();
void view();
void del();
void redo();
void search_by_name();
void search_by_company();
struct med
{
	char name[30];
	char company [30];
	float price;
	char exp_date[12];
	int mg;
	int quantity;
};
void main()
{
	menu();
}
void menu()
{

	int choice;
	printf("\n\n\t\t\t\t\t\t\t CS Pharmacy Medicine Record");
	printf("\n\t\t\t\t\t____________________________________________________________________");
	printf("\n\n\t\t\t\t\t\t\t1. Add a new medicine in record.");
	printf("\n\n\t\t\t\t\t\t\t2. View all available medicines.");
	printf("\n\n\t\t\t\t\t\t\t3. Search a medicine.");
	printf("\n\n\t\t\t\t\t\t\t4. Delete a medicine from record.");
	printf("\n\n\t\t\t\t\t\t\t5: Exit.");
	printf("\n\t\t\t\t\t____________________________________________________________________ ");
	printf("\n\n\t\t\t\t\t\t\tEnter your choice: ");
	scanf("%d", &choice);
	switch(choice)
	{
		case 1:
			add();
			break;
		case 2:
			view();
			break;
		case 3:
			search();
			break;
		case 4:
			del();
			break;
		case 5:
			exit(0);
			break;
		default:
			printf("Invalid Input!!!");	
	}
}
void add()
{
	FILE *fp;
	struct med m;
	char another;
	system("cls");
	fp=fopen("sahil.txt","ab+");
	if (fp==NULL)
	{
		printf("Unable To File the File.");
		getch();
		exit(1);
	}
	fflush(stdin);
	printf("\n\n\t\t\t\t\t\t\tAdd a medicine in the record."); 
	do
	{
		printf("\n\t\t\t\t\t____________________________________________________________________");
		printf("\n\n\t\t\t\t\t\tName of the medicine: ");
		gets(m.name);
		printf("\n\n\t\t\t\t\t\tName of the company: ");
		gets(m.company);
		printf("\n\n\t\t\t\t\t\tMG:");
		scanf("%d",&m.mg);
		fflush(stdin);
		printf("\n\n\t\t\t\t\t\tExp date: ");
		gets(m.exp_date);
		printf("\n\n\t\t\t\t\t\tPrice: ");
		scanf("%f",&m.price);
		printf("\n\n\t\t\t\t\t\tQuantity: ");
		scanf("%d",&m.quantity);
		fwrite(&m,sizeof(struct med),1,fp);
		printf("\n\t\t\t\t\t____________________________________________________________________");
		printf("\n\n\t\t\t\t\t\t\t\tNew med added successfully");
		fflush(stdin);
		printf("\n\n\t\t\t\t\t\t\t\tDo you want to add again?");
		scanf("%c",&another);
		fflush(stdin);
	}
	while(another=='y'|| another =='Y');
	fclose(fp);
	fflush(stdin);
	redo();
}
void search()
{
	char a;
	int choose;
	system("cls");
	printf("\n\n\t\t\t\t\t\t\tSearch for required medicine.");
	printf("\n\t\t\t\t\t____________________________________________________________________");
	printf("\n\n\t\t\t\t\t\t\t1. Search by name of medicine.");
	printf("\n\n\t\t\t\t\t\t\t2. Search by name name of the company.");
	printf("\n\t\t\t\t\t____________________________________________________________________");
	fflush(stdin);
	printf("\n\n\t\t\t\t\t\t\tEnter your choice: ");
	scanf("%d",&choose);
	switch(choose)
	{
		case 1:
			search_by_name();
		case 2:
			search_by_company();
		default:
			printf("\n\n\t\t\t\t\t\t\tinvalid Input");
			fflush(stdin);
			printf ("\n\n\t\t\t\t\t\t\tDo you want to enter again?");
			scanf("%c",&a);
			if(a=='y'||a=='Y')
			{
				search();
			}
			else
			{
				fflush(stdin);
				redo();
			}
	}
}
void search_by_name()
{
	FILE *fp;
	struct med m;
	char med_name[20];
	fflush(stdin);
	printf("\n\t\t\t\t\t____________________________________________________________________");
	printf("\n\n\t\t\t\t\t\t\t Enter the name of medicine: ");
	gets(med_name);
	system("cls"),
	fp=fopen("sahil.txt","r");
	if(fp==NULL)
	{
		printf("File Not Found");
		getch();
		exit(0);
	}
	printf("\n\n\t\t\t\t\t\t\tThe Details Of Medicine %s",med_name);
	printf("\n\t_____________________________________________________________________________________________________________________________________");
	printf("\n\n\t\t\tName\t\t\tCompany\t\t\tExp Date\t  Price\t\t  MG\t\tQuantity");
	printf("\n\t_____________________________________________________________________________________________________________________________________");
	while( fread(&m,sizeof(struct med),1,fp))
	{
		if(strcmp(m.name,med_name)==0)
		{
			printf("\n\t\t\t%-24s %-22s  %-15s   %-14g %-15d %d",m.name,m.company,m.exp_date,m.price,m.mg,m.quantity);
		}
	}
	fclose(fp);
	fflush(stdin);
	redo();
}
void search_by_company()
{
	char company_name[20];
	FILE *fp;
	struct med m;
	fflush(stdin);
	printf("\n\t\t\t\t\t____________________________________________________________________");
	printf("\n\n\t\t\t\t\t\t\tEnter the name of the company: ");
	gets(company_name);
	system("cls");
	fp=fopen("sahil.txt","r");
	if(fp==NULL)
	{
		printf("File Not Found");
		getch();
		exit(0);
	}
	printf("\n\n\t\t\t\t\t\t\tThe Details Of Medicine of %s",company_name);
	printf("\n\t_____________________________________________________________________________________________________________________________________");
	printf("\n\n\t\t\tName\t\t\tCompany\t\t\tExp Date\t  Price\t\t  MG\t\tQuantity");
	printf("\n\t_____________________________________________________________________________________________________________________________________ ");
	while(fread(&m,sizeof(struct med),1,fp))
	{
		if(strcmp(m.company,company_name)==0)
		{
			printf("\n\t\t\t%-24s %-22s  %-15s   %-14g %-15d %d",m.name,m.company,m.exp_date,m.price,m.mg,m.quantity);
		}
	}
	fclose(fp);
	fflush(stdin);
	redo();
}
void view()
{
	FILE *fp;
	struct med m;
	fp=fopen("sahil.txt","rb");
	if(fp==NULL)
	{
		printf("File Not Found!!!");
		getch();
		exit(0);
	}
	system("cls");
	printf("\n\n\t\t\t\t\t\t\t Viewing All The Available Medicine.");
	printf("\n\t_____________________________________________________________________________________________________________________________________ ");
	printf("\n\n\t\t\tName\t\t\tCompany\t\t\tExp Date\t  Price\t\t  MG\t\tQuantity");
	printf("\n\t_____________________________________________________________________________________________________________________________________  ");
	while(fread(&m,sizeof(struct med),1,fp))
	{
		printf("\n\n\t\t\t%-24s %-22s  %-15s   %-14g %-15d %d",m.name,m.company,m.exp_date,m.price,m.mg,m.quantity);
	}
	fclose(fp);
	fflush(stdin);
	redo();
	getch();
}
void del()
{
	FILE *fp,*ft;
	struct med m;
	char med_name[20];
	fp=fopen("sahil.txt","rb");
	if(fp==NULL)
	{
		printf("File Not Found!!!");
		getch();
		exit(0);
	}
	system("cls");
	printf("\n\n\t\t\t\t\t\t\tViewing All The Available Medicine.");
	printf("\n\t_____________________________________________________________________________________________________________________________________ ");
	printf("\n\n\t\t\tName\t\t\tCompany\t\t\tExp Date\t  Price\t\t  MG\t\tQuantity");
	printf("\n\t_____________________________________________________________________________________________________________________________________  ");
	while(fread(&m,sizeof(struct med),1,fp))
	{
		printf("\n\n\t\t\t%-24s %-22s  %-15s   %-14g %-15d %d",m.name,m.company,m.exp_date,m.price,m.mg,m.quantity);
	}
	fclose(fp);
	fflush(stdin);	
	printf("\n\t_____________________________________________________________________________________________________________________________________ ");
	printf("\n\n\t\t\t\t\t\t\tEnter the name of medicine you want to delete:");
	gets(med_name);
	fp = fopen("sahil.txt","rb+");
	ft=fopen("copy.txt","ab+");
	if (fp==NULL)
	{
		printf("File Not found");
		getch();
		exit(0);
	}
	while(fread(&m,sizeof(struct med), 1,fp))
	{
		if(strcmp(med_name,m.name)!=0)
		{
			fwrite(&m,sizeof(struct med), 1,ft);
		}
	}
	fclose(fp);
	fclose(ft);
	remove("sahil.txt"); 
	rename("copy.txt","sahil.txt");
	printf("\n\n\t\t\t\t\t\t\tRecord of Medicine Deleted Successfully"); 
	fflush(stdin);
	redo();
}
void redo()
{
	char ans;
	printf("\n\t_____________________________________________________________________________________________________________________________________");
	printf("\n\n\t\t\t\t\t\t\tDo you want to continue the operation? ");
	scanf("%c",&ans);
	system("cls");
	if(ans=='y' || ans=='?')
	{
		menu();
	}
	else
		{
		printf("\n\n\t\t\t\t\t\t\tThank you!!!");
		printf("\n\n\n");
		exit(0);
		}	
}

