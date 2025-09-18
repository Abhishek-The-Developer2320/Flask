from basic import db,Puppy,app
# ceate
with app.app_context():
    if not Puppy.query.filter_by(name='Rufus'):
        my_puppy = Puppy('Rufus',5)
        db.session.add(my_puppy)
        db.session.commit()

    #read
    all_puppies = Puppy.query.all()
    print(all_puppies)

    #select
    puppy_one = db.session.get(Puppy,1)
    # puppy_one = Puppy.query.get(1)
    print(puppy_one.name)

    #filters
    #produce some sql code
    puppy_frankie = Puppy.query.filter_by(name='Frankie')
    print(puppy_frankie.all())


    #update

    # first_puppy=Puppy.query.get(1)
    first_puppy = db.session.get(Puppy,1)
    first_puppy.age=10
    db.session.add(first_puppy)
    db.session.commit()

    #delete
    second_pup = db.session.get(Puppy,2)
    db.session.delete(second_pup)
    db.session.commit()
    
    all_puppies = Puppy.query.all()
    print(all_puppies)