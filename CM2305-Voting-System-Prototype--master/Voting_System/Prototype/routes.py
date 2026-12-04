#####CYMRAEG########
@app.route('/cartref')
def cartref():
    return render_template('cartref.html', title='首頁')

@app.route("/mewngofnodi", methods=['GET', 'POST'])
def mewngofnodi():
    form = Mewngofnodi()
    if request.method == 'POST':
        user = Users.query.filter_by(Email=form.email.data).first()
        if user is not None and user.verify_password(hashlib.sha256(form.password.data.encode()).hexdigest()) and user.verify_totp(form.otp_secret.data):
            login_user(user)
            flash("您已成功登入！", "success")
            return redirect(url_for('cartref'))
        else:
            flash("電子郵件、密碼或驗證碼錯誤，請重試。", "danger")
            return redirect(url_for('mewngofnodi'))
    return render_template('mewngofnodi.html', title="登入", form=form)

@app.route("/cofrestrwch", methods=['GET','POST'])
def cofrestrwch():
    form = Cofrestrwch()
    if request.method == 'POST':
        if form.validate_on_submit()& (db.session.query(db.session.query(Users).filter_by(Email=form.email.data).exists()).scalar() == False):
            hashed_password = hashlib.sha256(form.password.data.encode()).hexdigest()
            user = Users(Email=form.email.data, PwdHash=hashed_password)
            db.session.add(user)
            db.session.commit()
            flash("帳戶已建立，請掃描 QR Code 以取得您的雙重驗證碼", 'success')
            session['email'] = user.Email
            return redirect(url_for('dilysu_dau_ffactor'))
    return render_template('cofrestrwch.html', title="註冊", form=form)

@app.route("/dwyffactor")
def dilysu_dau_ffactor():
	if 'email' not in session:
		return redirect(url_for('cartref'))
	user = Users.query.filter_by(Email=session['email']).first()
	if user is None:
		return redirect(url_for('cartref'))
	return render_template('dilysu_dau_ffactor.html', title='雙重驗證')

@app.route("/Pleidleisiwch", methods=['GET','POST'])
@login_required
def Pleidleisiwch():
    if current_user.check_vote_eligibility() & current_user.check_has_voted():
        form = Pleidleisio()
        #generates a form based on the political parties in the political party table
        form.chosenParty.choices = [(PoliticalParty.UId, PoliticalParty.Name) for PoliticalParty in PoliticalParty.query.all()]
        parties = PoliticalParty.query.all()
        if request.method == 'POST':
            timestamp = datetime.datetime.now()
            #creates vote object with the users choice of political party
            vote = Vote(PoliticalPartyID=form.chosenParty.data, VoteTimestamp=timestamp)
            db.session.add(vote)
            #executes a custom sql statement to make the user HasVoted column = 1
            current_user.user_has_voted()
            db.session.commit()
            return redirect(url_for('diolch'))
        return render_template('pleidleisio.html', politicalparty=parties, title="投票頁面", form=form)
    elif current_user.check_vote_eligibility() == False:
        return redirect(url_for('hebgofrestru'))
    elif current_user.check_has_voted() == False:
        return redirect(url_for('wedipleidleisio'))

@app.route('/hebgofrestru')
def hebgofrestru():
    return render_template('hebgofrestru.html', title='尚未登記')

@app.route('/wedipleidleisio')
def wedipleidleisio():
    return render_template('wedipleidleisio.html', title='您已投過票')

@app.route("/diolch", methods=['GET', 'POST'])
def diolch():
    return render_template('diolch.html', title="感謝您的投票！")

@app.context_processor
def inject_admin_url():
    return dict(admin_url=os.environ.get('ADMIN_URL', 'https://onrender.com'))
